from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
    max_tokens=500
)

messages = [
    SystemMessage(content = "You are a helpful AI assistant"),
    HumanMessage(content = "Tell me about Langchain.")
]

result = llm.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)