from pydantic import BaseModel

class BookSchema(BaseModel):
    id: int 

class BookAddSchema(BookSchema):
    title: str
    author: str
    book_pages: int

class Config:
    from_attributes = True