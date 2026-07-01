import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json"
}

def call_llm(prompt: str) -> str:
    payload = {
        "model": "nvidia/nemotron-3-super-120b-a12b:free",
        "messages": [{"role": "user", "content": prompt}]
    }
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.json()["choices"][0]["message"]["content"]

def draft_rti(user_problem: str, state: str) -> str:
    prompt = f"""
You are an expert RTI (Right to Information) consultant in India.

A citizen has the following problem:
\"\"\"{user_problem}\"\"\"

State: {state}

Your job:
1. Identify the correct Public Authority to address the RTI to
2. Draft a legally correct RTI application under the RTI Act 2005
3. Use formal language
4. Keep it concise and specific
5. End with standard RTI closing (seeking response within 30 days)

Return ONLY the RTI application text. Nothing else.
"""
    return call_llm(prompt)


def explain_rti_response(rti_response_text: str) -> str:
    prompt = f"""
You are an RTI expert helping a common Indian citizen.

They received this official RTI response:
\"\"\"{rti_response_text}\"\"\"

Explain this in simple plain English (no legal jargon):
1. What did the authority say?
2. Did they fulfill the RTI or reject it?
3. If rejected, what should the citizen do next?
"""
    return call_llm(prompt)