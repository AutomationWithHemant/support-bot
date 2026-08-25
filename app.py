from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from rag_bot import ask

app = FastAPI(title = "Qodebench Support Bot")

class Question(BaseModel):
    question: str

@app.post("/chat")
def chat(payload: Question):
    return{"answer": ask(payload.question)}

