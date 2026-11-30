from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embedding = OpenAIEmbeddings(
    model="openai/text-embedding-3-small",   # embedding model available on OpenRouter
    dimensions = 32,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

result = embedding.embed_query("What is the capital of Germany?")
print(result)