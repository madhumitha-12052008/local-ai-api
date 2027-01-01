from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Note, QAHistory
from app.schemas import (
    NoteCreate,
    NoteUpdate,
    NoteResponse,
    AskRequest,
    AskResponse,
    HistoryResponse
)
from app.ai import generate_answer

app = FastAPI(title="Local AI-Powered CRUD API")

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Local AI-Powered CRUD API is running"}


# CREATE NOTE
@app.post("/notes", response_model=NoteResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# READ ALL NOTES
@app.get("/notes", response_model=list[NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()


# READ SINGLE NOTE
@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


# UPDATE NOTE
@app.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(
    note_id: int,
    updated_note: NoteUpdate,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    return note


# DELETE NOTE
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}


# ASK LOCAL AI
@app.post("/ai/ask", response_model=AskResponse)
def ask_ai(request: AskRequest, db: Session = Depends(get_db)):
    try:
        answer = generate_answer(request.question)
    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Ollama AI service is unavailable"
        )

    history = QAHistory(
        question=request.question,
        answer=answer
    )

    db.add(history)
    db.commit()

    return {
        "question": request.question,
        "answer": answer
    }


# GET AI HISTORY
@app.get("/ai/history", response_model=list[HistoryResponse])
def get_ai_history(db: Session = Depends(get_db)):
    return db.query(QAHistory).order_by(
        QAHistory.id.desc()
    ).all()
