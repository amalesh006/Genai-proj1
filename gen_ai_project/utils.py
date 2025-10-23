import os
from typing import Dict

def load_prompt_from_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()

def format_response(resp: Dict) -> str:
    # Expecting OpenAI-style response with choices[0].text or .message content
    if not resp:
        return "<empty response>"
    # Handle ChatCompletion-like
    if "choices" in resp and len(resp["choices"])>0:
        choice = resp["choices"][0]
        # Chat-style (gpt-3.5-turbo+) 
        if "message" in choice and "content" in choice["message"]:
            return choice["message"]["content"].strip()
        # Completion-style
        if "text" in choice:
            return choice["text"].strip()
    # Fallback
    return str(resp)