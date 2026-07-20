from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from books.schemas import BookSchema, BookAddSchema
from books.repository import BookRepository

router = APIRouter(prefix="/books", tags=["Книги"])

@router.post("", response_model=BookSchema)
async def add_book(
    book_data: BookAddSchema,
    session: AsyncSession = Depends(get_session)
):
    new_book = await BookRepository.add_one(session, book_data)
    return new_book