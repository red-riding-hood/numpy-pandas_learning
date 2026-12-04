import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_URL"),
)

response= client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role":"user","content":"你是谁？"}
    ]
)

print(response.choices[0].message.content)
