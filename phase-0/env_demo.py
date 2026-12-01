import os
from dotenv import load_dotenv

load_dotenv()

name = os.getenv("MY_NAME")
key = os.getenv("API_KEY")

print(f"Hello, {name}")

if key:
    print(f"API key loaded: {key[:4]}...{key[-4:]}")
else:
    print("No API_KEY found. Check your .env file.")