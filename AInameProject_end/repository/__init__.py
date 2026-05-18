from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models import Book
from schemas import BookCreate, BookUpdate

class BookRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self):
        result = await self.db.execute(select(Book))
        return result.scalars().all()

    async def get_by_id(self, book_id: int):
        result = await self.db.execute(select(Book).where(Book.id == book_id))
        return result.scalar_one_or_none()

    async def create(self, book_create: BookCreate):
        book = Book(**book_create.dict())
        self.db.add(book)
        await self.db.commit()
        await self.db.refresh(book)
        return book

    async def update(self, book_id: int, book_update: BookUpdate):
        book = await self.get_by_id(book_id)
        if not book:
            return None
        update_data = book_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(book, key, value)
        await self.db.commit()
        await self.db.refresh(book)
        return book

    async def delete(self, book_id: int):
        book = await self.get_by_id(book_id)
        if not book:
            return None
        await self.db.delete(book)
        await self.db.commit()
        return book

from .user_repo import UserRepository
from .email_code_repo import EmailCodeRepository
