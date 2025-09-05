import os
import json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def moderate(text: str) -> bool:
    """Return True if content is safe to classify."""
    mod = client.moderations.create(model="omni-moderation-latest", input=text)
    categories = dict(mod.results[0].categories)
    # True -> the content is safe
    flagged = any(v is True for v in categories.values())
    return not flagged

def classify_comment(text: str, lang_hint: str | None = None, schema: dict = None) -> dict:
    sys = (
        "You are a precise comment classifier"
        "Use only the allowed labels"
        "Multiple topics allowed. Keep rationale short (<=20 words)"
        "Rationale should be written in spanish"
    )
    user = f"Comment: {text}\nLanguage hint: {lang_hint or 'unknown'}"
    resp = client.responses.create(
        model="gpt-5-mini",
        input=[{"role": "system", "content": sys},
               {"role": "user", "content": user}],
        text={"format": {
            "type": "json_schema",
            "name": schema["name"],
            "schema": schema["schema"]
        }},
    )
    return json.loads(resp.output_text)
