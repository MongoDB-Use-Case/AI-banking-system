import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


# =====================================================
# JSON Response (RM Copilot)
# =====================================================

def ask_ollama_json(prompt: str):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.2,
            "num_predict": 1024
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        return response.json()["response"]

    except Exception as e:

        return {
            "error": str(e)
        }


# =====================================================
# Natural Language Response (AI Chat)
# =====================================================

def ask_ollama_text(prompt: str):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 512
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        return response.json()["response"]

    except Exception as e:

        return {
            "error": str(e)
        }


# =====================================================
# Backward Compatibility
# =====================================================

def ask_ollama(prompt: str):
    return ask_ollama_json(prompt)