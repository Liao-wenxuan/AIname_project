from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, exists
from datetime import datetime, timedelta
from models.user import User
from schemas.user import UserCreate, UserUpdate, UserCreateSchema

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> User | None:
        async with self.session.begin():
            user = await self.session.scalar(select(User).where(User.email==email))
            return user

    async def email_is_exist(self, email: str) -> bool:
        async with self.session.begin():
            stmt = select(exists().where(User.email == email))
            return await self.session.scalar(stmt)

    async def create(self, user_schema: UserCreateSchema) -> User:
        async with self.session.begin():
            data = user_schema.model_dump()
            data['hashed_password'] = data.pop('password', '')
            user = User(**data)
            self.session.add(user)
            return user

    async def get_all(self):
        async with self.session.begin():
            result = await self.session.execute(select(User))
            return result.scalars().all()

    async def get_by_id(self, user_id: int) -> User | None:
        async with self.session.begin():
            return await self.session.scalar(select(User).where(User.id == user_id))

    async def get_by_username(self, username: str) -> User | None:
        async with self.session.begin():
            return await self.session.scalar(select(User).where(User.username == username))

    async def update(self, user_id: int, user_update: UserUpdate) -> User | None:
        user = await self.session.scalar(select(User).where(User.id == user_id))
        if not user:
            return None
        update_data = user_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            if key == "password":
                setattr(user, "hashed_password", value)
            else:
                setattr(user, key, value)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def delete(self, user_id: int) -> User | None:
        async with self.session.begin():
            user = await self.session.scalar(select(User).where(User.id == user_id))
            if not user:
                return None
            await self.session.delete(user)
            return user
