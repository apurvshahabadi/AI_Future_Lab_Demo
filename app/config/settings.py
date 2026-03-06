import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model names
GENERATOR_MODEL = "llama-3.3-70b-versatile"
JUDGE_MODEL = "groq/compound-mini"