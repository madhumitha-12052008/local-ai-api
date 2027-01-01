# Local AI-Powered CRUD API

## Project Description
The Local AI-Powered CRUD API is a Python-based application that combines CRUD operations with a locally running AI model. It allows users to create, read, update and delete notes, and ask questions to an AI model without depending on external AI APIs.

## Technologies Used
- Pythongit clone https://github.com/madhumitha-12052008/local-ai-api.git FastAPI
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2:1B
- Linux (Ubuntu WSL)
- systemd

## Features
1. Create new notes.
2. View all saved notes.
3. View individual notes.
4. Update existing notes.
5. Delete notes.
6. Ask questions using local AI.
7. Store AI questions and answers in SQLite.
8. Run the API as a Linux background service.

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/madhumitha-12052008/local-ai-api.git
cd local-ai-api
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama
Install Ollama using its official Linux installation instructions.

Download the model:
```bash
ollama pull llama3.2:1b
```

### 5. Run the API
```bash
uvicorn app.main:app --reload
```

Open API documentation:
http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /notes | Create a note |
| GET | /notes | Get all notes |
| GET | /notes/{note_id} | Get one note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |
| POST | /ai/ask | Ask the local AI |
| GET | /ai/history | View AI history |

## AI Model
The project uses the Llama 3.2:1B model through Ollama. The model runs locally and generates answers without requiring an external AI API.

## Database
SQLite is used to store notes and AI question-and-answer history.

## Project Objective
The main objective is to develop a locally hosted API that combines database-based CRUD operations with AI-powered question answering.

## Author
Madhumitha S
