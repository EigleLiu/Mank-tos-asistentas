# Mank-tos-asistentas
Individuali užduotis

## Exercise Assistant (Streamlit)

This project contains a small Streamlit application that generates a tailored one-week workout plan using either a local Gemma model (via Ollama) or Qwen3 14B via the OpenRouter API.

Features:
- Choose between two LLM options:
  - Gemma 3 4B (local via Ollama)
  - Qwen3 14B (via OpenRouter API)
- Enter user age, known health issues, available time per day, and goal (lose weight / gain muscle).
- Generate a clearly structured one-week workout plan. The assistant introduces itself as an agent of "UAB Sveikata" and ends with the required disclaimer.

## Files added
- `app.py` – Streamlit application entrypoint.
- `llm_client.py` – Helper to call either Ollama (local Gemma) or OpenRouter (Qwen3).
- `requirements.txt` – Python dependencies.

## Quick start

1. Create a Python virtual environment and activate it.

	For bash on Windows (Git Bash / WSL):

	```bash
	python -m venv .venv
	source .venv/Scripts/activate  # or source .venv/bin/activate depending on environment
	pip install -r requirements.txt
	```

2. If you plan to use the local Gemma model, install and run Ollama and ensure the model `gemma:3-4b` is available:

	- See `docs/ollama.md` for notes and examples.

3. If you plan to use Qwen3 via OpenRouter, get an OpenRouter API key and enter it in the app when prompted. See `docs/openrouter.md` for details.

4. Run the Streamlit app:

	```bash
	streamlit run app.py
	```

5. Use the UI to select model, enter age, health information, available time, and goal, then click "Generate workout".

## Notes
- The app will attempt to call a local Ollama instance at its default HTTP API if you select the Gemma model. Ensure Ollama is running (`ollama serve`) and the model is present.
- The OpenRouter integration requires a valid API key. OpenRouter endpoints and exact model names may change; refer to `docs/openrouter.md`.

## Disclaimer
This tool produces AI-generated exercise recommendations. It is not a substitute for professional medical advice.

---

For details on using Ollama or OpenRouter, see the files in the `docs/` directory.
