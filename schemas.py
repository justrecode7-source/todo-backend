from pydantic import BaseModel

class BookCreateSchema(BaseModel):
    book: str

