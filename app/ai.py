import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def generate_answer(question: str) -> str:
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        data = response.json()
        return data["response"]

    except requests.exceptions.RequestException as e:
        raise RuntimeError("Ollama is unavailable") from e
