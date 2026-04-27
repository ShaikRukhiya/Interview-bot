import json
import os
import re

from openai import OpenAI


def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY environment variable is required to evaluate answers."
        )
    return OpenAI(api_key=api_key)


def clean_response_text(text):
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```", 1)[1]
        text = text.rsplit("```", 1)[0]
    return text.strip()


def parse_response(text):
    text = clean_response_text(text)
    try:
        payload = json.loads(text)
        return {
            "score": payload.get("score", "N/A"),
            "feedback": payload.get("feedback", ""),
            "improvement": payload.get("improvement", ""),
        }
    except json.JSONDecodeError:
        fallback = {
            "score": "N/A",
            "feedback": text,
            "improvement": "",
        }
        match = re.search(r"score[:\s]*([0-9]+(?:\.[0-9]+)?)(?:/10)?", text, re.IGNORECASE)
        if match:
            fallback["score"] = match.group(1)
        return fallback


def evaluate_answer(user_answer, question):

    client = get_openai_client()

    prompt = f"""
You are an interview evaluator. Return EXACT JSON only.

Question:
{question}

Candidate Answer:
{user_answer}

Respond with a JSON object using only these keys:
{{"score": "<score>", "feedback": "<feedback>", "improvement": "<improvement>"}}
Do not include any extra text, markdown, or explanation.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=400,
    )

    content = response.choices[0].message.content
    return parse_response(content)