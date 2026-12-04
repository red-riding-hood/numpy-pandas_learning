import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_SECRET = os.getenv("OPENAI_API_SECRET")

print(OPENAI_API_KEY)
print(OPENAI_API_SECRET)