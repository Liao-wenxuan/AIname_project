from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from core import Base

class EmailCode(Base):
    __tablename__ = "email_codes"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), nullable=False, index=True)
    code = Column(String(6), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=False)
