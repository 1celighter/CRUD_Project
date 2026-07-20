from sqlalchemy.ext.asyncio import AsyncSession
from books.models import BookModel
from books.schemas import BookAddSchema

class BookRepository:
    @classmethod
    async def add_one(cls, session: AsyncSession, data: BookAddSchema) -> BookModel:
        new_book = BookModel(**data.model_dump())

        session.add(new_book)
        await session.commit()
        await session.refresh(new_book)
        return new_book