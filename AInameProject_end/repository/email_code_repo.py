from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from datetime import datetime, timedelta
from models import EmailCode
from schemas import EmailCodeCreate

class EmailCodeRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, email: str, code: str) -> EmailCode:
        async with self.session.begin():
            expires_at = datetime.now() + timedelta(minutes=5)
            email_code = EmailCode(
                email=email,
                code=code,
                expires_at=expires_at
            )
            self.session.add(email_code)
            return email_code

    async def check_email_code(self, email: str, code: str) -> bool:
        async with self.session.begin():
            stmt = select(EmailCode).where(
                EmailCode.email == email,
                EmailCode.code == code
            )
            email_code: EmailCode | None = await self.session.scalar(stmt)
            
            if email_code is None:
                return False
            
            if datetime.now() > email_code.expires_at:
                return False
            
            await self.session.delete(email_code)
            return True

    async def get_latest_by_email(self, email: str):
        async with self.session.begin():
            stmt = select(EmailCode).where(
                EmailCode.email == email
            ).order_by(EmailCode.created_at.desc())
            
            result = await self.session.execute(stmt)
            return result.scalar_one_or_none()

    async def cleanup_expired_codes(self):
        async with self.session.begin():
            stmt = delete(EmailCode).where(EmailCode.expires_at < datetime.now())
            await self.session.execute(stmt)
