import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_case_sheet(transcript):
    """
    Transcript → Groq → Clean structured JSON
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a strict medical data extraction system. "
                    "Return ONLY valid JSON. No markdown, no ```json, no explanation."
                )
            },
            {
                "role": "user",
                "content": f"""
You are a homeopathy clinical assistant.

Extract medical information from this transcript.

RULES:
- Do NOT guess missing symptoms
- Convert Hindi/English to clean medical English
- Return ONLY valid JSON (no markdown)

TRANSCRIPT:
{transcript}

OUTPUT FORMAT:
{{
  "chief_complaint": "",
  "duration": "",
  "mental_symptoms": [],
  "general_symptoms": [],
  "sleep": "",
  "appetite": "",
  "thirst": "",
  "thermal_state": "",
  "modality_better": "",
  "modality_worse": "",
  "cravings": []
}}
"""
            }
        ],
        temperature=0.2
    )

    raw = response.choices[0].message.content

    # --- CLEAN MODEL OUTPUT ---
    cleaned = re.sub(r"```json|```", "", raw).strip()

    # --- SAFE JSON PARSE ---
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        # fallback (so app never crashes)
        return {
            "error": "Invalid JSON from model",
            "raw_output": raw
        }