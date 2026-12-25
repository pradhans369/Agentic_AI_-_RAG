import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv



load_dotenv()

chat_model = ChatOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
    model="openai/gpt-oss-120b",
    max_tokens=256,
)

message = [
    ("system", "You are a helpful Python tutor."),
    ("human", "Explain RAG in 3 bullet points."),
]

response = chat_model.invoke(message)
print(response.content)

user_prompt = input("Ask: ")
print(chat_model.invoke(user_prompt).content)

