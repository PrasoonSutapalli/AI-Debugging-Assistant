import os

from dotenv import load_dotenv

import google.generativeai as genai


load_dotenv()

genai.configure(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def generate_answer(
    error,
    retrieved_context
):

    prompt = f"""
You are an expert AI Debugging Assistant.

Analyze the error using the
retrieved context.

Error:
{error}

Retrieved Context:
{retrieved_context}

Return the answer in the
following format:

ROOT CAUSE

SOLUTION

COMMANDS / CODE

PREVENTION TIPS

Rules:
- Keep answers concise.
- Focus on debugging.
- Provide actionable fixes.
- Use markdown formatting.
"""

    response = (
        model.generate_content(
            prompt
        )
    )

    return response.text