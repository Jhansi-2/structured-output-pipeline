import json
import os
from typing import Any

from dotenv import load_dotenv
from google import genai

from src.preprocessor import clean_text
from src.schemas import ResumeData

load_dotenv()


class ResumeExtractor:
    """Extract structured resume information using Gemini."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is not configured. "
                "Please add it to your .env file."
            )

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-3.6-flash"

    def extract(self, text: str) -> ResumeData:
        """Clean, extract, and validate resume information."""

        cleaned_text = clean_text(text)

        if not cleaned_text:
            raise ValueError("Input text is empty.")

        prompt = f"""
You are a reliable information extraction system.

Extract information from the resume text below.

IMPORTANT RULES:

1. Return ONLY valid JSON.
2. Do not invent information.
3. If information is missing, use null.
4. skills must be a list of strings.
5. education must be a list of strings.
6. experience_years must be a number or null.
7. Preserve the meaning of the original text.

Use exactly this JSON structure:

{{
    "name": "string",
    "email": "string or null",
    "phone": "string or null",
    "job_title": "string or null",
    "company": "string or null",
    "experience_years": "number or null",
    "skills": [],
    "education": []
}}

Resume text:

{cleaned_text}
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        raw_output = response.text.strip()

        # Remove Markdown code fences if Gemini returns them.
        if raw_output.startswith("```"):
            raw_output = raw_output.replace("```json", "")
            raw_output = raw_output.replace("```", "")
            raw_output = raw_output.strip()

        try:
            data: dict[str, Any] = json.loads(raw_output)

        except json.JSONDecodeError as exc:
            raise ValueError(
                "The AI returned invalid JSON."
            ) from exc

        # Validate the AI output.
        return ResumeData.model_validate(data)