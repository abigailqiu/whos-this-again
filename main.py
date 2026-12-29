from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from llm import prompt
from extract_book import get_context
from pathlib import Path

app = FastAPI()

class Ask(BaseModel): 
    passage: str #highlighted text sent in by user
    question: str #question user asks
    title: str

@app.post("/ask")
def ask(body: Ask): 
    try: 
        context = get_context(body.passage, body.title)
    except FileNotFoundError: 
        raise HTTPException(status_code= 404, detail= "Book not found in database")
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    output = prompt(context, body.passage, body.question)
    return output

@app.get("/books_list") 
def get_books(): 
    directory = Path("books/")
    books_list = [f.stem for f in directory.iterdir() if f.is_file() and f.suffix == ".epub"]
    return books_list 