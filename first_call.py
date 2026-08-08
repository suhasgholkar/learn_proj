import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPEN_API_KEY")
if not api_key:
    print("Error: OPEN AI Key not found")
    sys.exit(1)

client = OpenAI(api_key=api_key)
model = os.getenv("OPEN_AI_MODEL", "gpt-4.1-mini")
prompt = "Write a short greeting to a user learning Python."

try:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=100,
    )
    #print(response.choices[0].message.content)
    print(response)
except Exception as e:
    print(f"An error occurred: {e}")