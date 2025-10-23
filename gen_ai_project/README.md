# GenAI Project - Minimal Python Starter

This is a minimal starter project for Gen AI experiments in Python.

## Contents
- `main.py` — simple CLI that sends a prompt to OpenAI (or a local stub).
- `utils.py` — helper functions (prompt building, output formatting).
- `requirements.txt` — Python dependencies.
- `example_prompts/sample_prompt.txt` — sample prompt to try.

## Setup
1. Create a virtual environment:
   ```
   python -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   .venv\Scripts\activate    # Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Add your OpenAI API key as an environment variable (if you want real API calls):
   ```
   export OPENAI_API_KEY="sk-..."
   ```
   On Windows (PowerShell):
   ```
   setx OPENAI_API_KEY "sk-..."
   ```
4. Run:
   ```
   python main.py --prompt-file example_prompts/sample_prompt.txt
   ```

## Notes
- `main.py` can run in `--mode stub` (no network) or `--mode openai` (attempt to call OpenAI).
- The project does **not** include any API keys.