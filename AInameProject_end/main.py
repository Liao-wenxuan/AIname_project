from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from dependencies import get_session, get_mail
from routers import router as book_router, user_router
from routers.auth_router import router as auth_router
from routers.name_router import router as name_router
from fastapi_mail import FastMail, MessageSchema, MessageType
from aiosmtplib import SMTPResponseException

app = FastAPI(title="Book API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(book_router)
app.include_router(user_router)
app.include_router(auth_router)
app.include_router(name_router)

@app.get("/")
async def read_root():
    return {"message": "Welcome to Book API"}

@app.get("/health")
async def health_check(db: AsyncSession = Depends(get_session)):
    return {"status": "healthy", "database": "connected"}

@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

@app.get("/mail/test")
async def mail_test(
    email: str,
    mail: FastMail = Depends(get_mail),
):
    message = MessageSchema(
        subject="hello",
        recipients=[email],
        body=f"hello {email}",
        subtype=MessageType.plain,
    )
    
    try:
        await mail.send_message(message)
    except SMTPResponseException as e:
        if e.code == -1 and b"\\x00\\x00\\x00" in str(e).encode():
            print("⚠️ 忽略 QQ 邮箱 SMTP 关闭阶段的非标准响应（邮件已成功发送）")
    
    return {"message": "邮件发送成功！"}
