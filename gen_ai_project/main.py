"""
Minimal GenAI CLI.
Usage:
    python main.py --prompt-file example_prompts/sample_prompt.txt --mode stub
    python main.py --prompt-file example_prompts/sample_prompt.txt --mode openai
Modes:
    - stub : returns a deterministic local response (no network).
    - openai : attempts to call the OpenAI API (requires OPENAI_API_KEY env var).
"""
import os
import json
import sys
import click
from utils import load_prompt_from_file, format_response

try:
    import openai
except Exception:
    openai = None

@click.command()
@click.option("--prompt-file", "-p", required=True, help="Path to prompt text file.")
@click.option("--mode", "-m", type=click.Choice(["stub", "openai"]), default="stub", help="Mode to run.")
@click.option("--model", default="gpt-3.5-turbo", help="Model to request when using OpenAI mode.")
def main(prompt_file, mode, model):
    prompt = load_prompt_from_file(prompt_file)
    print(f"Loaded prompt ({len(prompt)} chars). Running mode={mode}")

    if mode == "stub":
        # deterministic local stub response
        resp = {
            "choices": [
                {"message": {"content": f"[STUB RESPONSE] Received prompt: {prompt[:120].replace('\n',' ')}..."}}
            ]
        }
        print("---- RESPONSE ----")
        print(format_response(resp))
        return

    # mode == openai
    if openai is None:
        print("OpenAI SDK not installed. Please install requirements.txt", file=sys.stderr)
        sys.exit(2)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set in environment. Aborting.", file=sys.stderr)
        sys.exit(3)

    openai.api_key = api_key
    # Use ChatCompletion for modern models
    try:
        print("Sending request to OpenAI...")
        completion = openai.ChatCompletion.create(
            model=model,
            messages=[{"role":"user","content":prompt}],
            max_tokens=300,
            temperature=0.7
        )
        print("---- RESPONSE ----")
        print(format_response(completion.to_dict() if hasattr(completion,'to_dict') else completion))
    except Exception as e:
        print("Error while calling OpenAI API:", e, file=sys.stderr)
        sys.exit(4)

if __name__ == "__main__":
    main()