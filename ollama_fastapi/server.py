from fastapi import FastAPI
from ollama import Client

app = FastAPI()

client = Client(
    host="http://localhost:11434"
)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat")
def chat(prompt: str):
    response = client.chat(
        model="gemma2:2b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.message.content
