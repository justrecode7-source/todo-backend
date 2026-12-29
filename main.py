from fastapi import FastAPI, status
from schemas import BookCreateSchema

app = FastAPI()

book = ""

@app.post("/book", status_code=status.HTTP_201_CREATED)
def change_book(payload: BookCreateSchema):
    global book
    book = payload.book
    return {"book": book}


@app.get("/book", status_code=status.HTTP_200_OK)
def get_favorite_book():
    return f"Любимая книга: {book}"