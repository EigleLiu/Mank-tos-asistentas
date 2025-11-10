import json
from typing import Optional

import requests


def generate_text(model_choice: str, prompt: str, openrouter_api_key: Optional[str] = None, timeout: int = 60) -> str:
    """Generate text using either local Ollama (Gemma) or OpenRouter (Qwen3).

    model_choice: 'gemma' or 'openrouter'
    If using 'openrouter', provide openrouter_api_key.
    """
    model_choice = model_choice.lower()

    if model_choice == "gemma":
        # Try using the Ollama Python client if available
        try:
            from ollama import generate as ollama_generate

            resp = ollama_generate(model="gemma:3-4b", prompt=prompt)
            # Ollama's GenerateResponse may expose .response or .text
            text = getattr(resp, "response", None) or getattr(resp, "text", None) or str(resp)
            return text
        except Exception:
            # Fallback to low-level HTTP call to local Ollama REST API
            try:
                url = "http://localhost:11434/api/generate"
                payload = {"model": "gemma:3-4b", "prompt": prompt, "options": {"temperature": 0.5, "max_tokens": 800}}
                r = requests.post(url, json=payload, timeout=timeout)
                r.raise_for_status()
                data = r.json()
                # Ollama sometimes returns {'response': '...'} or {'text': '...'}
                return data.get("response") or data.get("text") or json.dumps(data)
            except Exception as e:
                raise RuntimeError(f"Failed to call local Ollama (Gemma): {e}")

    elif model_choice == "openrouter":
        if not openrouter_api_key:
            raise ValueError("OpenRouter API key is required for OpenRouter model.")

        # OpenRouter's public API is similar to an OpenAI-compatible endpoint. We'll try the chat completions endpoint.
        try:
            url = "https://api.openrouter.ai/v1/chat/completions"
            headers = {"Authorization": f"Bearer {openrouter_api_key}", "Content-Type": "application/json"}
            body = {
                "model": "qwen-3-14b",  # model name may vary; adjust if needed
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "max_tokens": 1000,
            }
            r = requests.post(url, headers=headers, json=body, timeout=timeout)
            r.raise_for_status()
            data = r.json()
            # Try several common shapes
            if "choices" in data and len(data["choices"]) > 0:
                message = data["choices"][0].get("message") or data["choices"][0].get("text")
                if isinstance(message, dict):
                    return message.get("content") or json.dumps(message)
                return message
            # Some OpenRouter responses may include 'output' or 'response'
            return data.get("output") or data.get("response") or json.dumps(data)
        except Exception as e:
            raise RuntimeError(f"Failed to call OpenRouter (Qwen3): {e}")

    else:
        raise ValueError("Unknown model_choice. Use 'gemma' or 'openrouter'.")
