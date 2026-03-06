from langchain_groq import ChatGroq
from app.config.settings import GROQ_API_KEY, GENERATOR_MODEL, JUDGE_MODEL


generator_llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=GENERATOR_MODEL,
    temperature=0
)

judge_llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=JUDGE_MODEL,
    temperature=0
)