from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict
import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
    max_tokens=500
)
#schema
class Review(TypedDict):

    summary: str
    sentiment: str

structured_llm = llm.with_structured_output(Review)
result = structured_llm.invoke("Please provide a summary and sentiment analysis of the following review: 'The product quality is excellent, but the delivery was delayed by a week.'")
print(result)
print(result['summary'])
print (result['sentiment'])