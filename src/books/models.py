from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class BookModel(Base):
    __tablename__ = "Книги"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    book_pages: Mapped[int] 