import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

def load_prompt_template():
    with open("../prompts/itinerary_prompt.txt", "r") as f:
        return f.read()

PROMPT_TEMPLATE = load_prompt_template()

def generate_itinerary(city: str, days: int, food: str) -> str:
    prompt = PROMPT_TEMPLATE.format(
        city=city,
        days=days,
        food=food
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )
    return response.text