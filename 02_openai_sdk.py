"""Call Gemini using the OpenAI SDK."""

import os

from openai import OpenAI

from config import MODEL  # importing config also loads .env

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful teacher."},
        {"role": "user", "content": "Explain what an API is in two sentences."},
    ],
)

print(response.choices[0].message.content)

print("\n--- usage ---")
print(response.usage)
