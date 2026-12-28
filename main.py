from fastapi import FastAPI
from pydantic import BaseModel
from llm import prompt
from extract_book import slice

app = FastAPI()

class Ask(BaseModel): 
    passage: str #highlighted text sent in by user
    question: str #question user asks
    title: str

@app.post("/ask")
def ask(body: Ask): 
    context = slice(body.passage, body.title)
    output = prompt(context, body.passage, body.question)
    return {"answer": output}  