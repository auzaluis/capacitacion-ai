from utils.utils_openai import *
import json
import csv

# Define your strict schema for Structured Outputs
schema = {
    "name": "CommentLabels",
    "schema": {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "sentiment": {"type": "string", "enum": ["positive","neutral","negative"]},
            "intent": {"type": "string", "enum": ["question","request","compliment","critique","thanks","other"]},
            "topics": {"type": "array", "items": {"type": "string", "enum": [
                "books","salary","career","math","ai_replacement","thanks",
                "data_engineering","data_science","learning_path","general"
            ]}},
            "confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "rationale": {"type": "string"}
        },
        "required": ["sentiment","intent","topics","confidence","rationale"]
    },
    "strict": True
}


with open("data/raw/tiktok_comments.json", "r", encoding="utf-8") as f:
    data = json.load(f)


# Flatten all comments (top-level + replies)
def iter_comments(d):
    for _, comments in d.items():
        for c in comments:
            yield c["cid"], c["text"], c.get("comment_language")
            # include replies if present
            for r in (c.get("reply_comment") or []):
                yield r["cid"], r["text"], r.get("comment_language")

results = []
for cid, text, lang in iter_comments(data):
    if not text:
        continue
    if moderate(text):
        labels = classify_comment(text, lang, schema)
    else:
        labels = {"sentiment": "neutral", "intent": "other", "topics": ["general"], "confidence": 0.0, "rationale": "flagged"}
    results.append({"cid": cid, "text": text, **labels})

# Save CSV
with open("data/transformed/tiktok_labelled_comments.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)
print("Wrote tiktok_labelled_comments.csv")