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


def fallback_score_answer(user_answer, question):
    """Simple keyword-based scoring when OpenAI API is unavailable."""
    user_answer_lower = user_answer.lower()
    question_lower = question.lower()
    
    keywords = {
        "what is python": ["programming language", "code", "interpreted"],
        "list vs tuple": ["mutable", "immutable", "brackets", "parentheses"],
        "what is a dictionary": ["key", "value", "hash", "map", "unordered"],
        "oop": ["class", "object", "inheritance", "polymorphism", "encapsulation"],
        "what is java": ["programming language", "jvm", "object-oriented"],
        "jvm": ["java virtual machine", "bytecode", "platform"],
        "inheritance": ["parent", "child", "extends", "base", "derived"],
        "polymorphism": ["method", "override", "interface", "different"],
        "data science": ["data", "analysis", "statistics", "machine learning"],
        "machine learning": ["algorithm", "model", "training", "prediction"],
        "overfitting": ["train", "test", "generalize", "memorize"],
        "regression": ["predict", "continuous", "linear", "relationship"],
    }
    
    score = 0
    found_keywords = 0
    
    for key, kws in keywords.items():
        if key in question_lower:
            for kw in kws:
                if kw in user_answer_lower:
                    found_keywords += 1
            break
    
    # Simple scoring: 0-3 keywords = low, 3-5 = medium, 5+ = high
    if len(user_answer.strip()) < 10:
        score = "2/10"
        feedback = "Answer is too short."
    elif found_keywords >= 5:
        score = "8/10"
        feedback = "Good answer with relevant concepts."
    elif found_keywords >= 3:
        score = "6/10"
        feedback = "Average answer with some relevant points."
    elif found_keywords >= 1:
        score = "4/10"
        feedback = "Basic answer but missing key concepts."
    else:
        score = "2/10"
        feedback = "Answer lacks relevant technical content."
    
    return {
        "score": score,
        "feedback": feedback,
        "improvement": "Try to include more technical terms and concepts.",
    }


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

    try:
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
            model="gpt-4o-mini",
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
    except Exception:
        # Fall back to simple keyword-based scoring
        return fallback_score_answer(user_answer, question)