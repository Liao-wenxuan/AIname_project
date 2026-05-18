from fastapi import APIRouter, Depends, Query, HTTPException
from typing import Annotated
from dependencies import get_mail, get_session
from fastapi_mail import FastMail, MessageSchema, MessageType
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import EmailStr
import string
import random
from repository import EmailCodeRepository, UserRepository
from aiosmtplib import SMTPResponseException
from schemas import ResponseOut
from schemas.user import RegisterIn, UserCreateSchema, LoginIn, LoginOut, UserSchema
from core.auth import auth_handler

router = APIRouter(prefix="/auth", tags=["user"])

@router.get("/code")
async def get_email_code(
    email: Annotated[EmailStr, Query(...)],
    mail: FastMail = Depends(get_mail),
    session: AsyncSession = Depends(get_session),
):
    source = string.digits * 4
    code = "".join(random.sample(source, 4))
    
    message = MessageSchema(
        subject="[知了课堂] 注册验证码",
        recipients=[email],
        body=f"您的验证码为：{code}，五分钟有效！",
        subtype=MessageType.plain
    )
    
    try:
        await mail.send_message(message)
    except SMTPResponseException as e:
        if e.code == -1 and b"\\x00\\x00\\x00" in str(e).encode():
            print("⚠️ 忽略 QQ 邮箱 SMTP 关闭阶段的非标准响应（邮件已成功发送）")
        else:
            raise HTTPException(status_code=500, detail="邮件发送失败！")
    
    email_code_repo = EmailCodeRepository(session=session)
    await email_code_repo.create(str(email), code)
    
    return ResponseOut()

@router.post(path="/register", response_model=ResponseOut)
async def register(
    data: RegisterIn,
    session: AsyncSession = Depends(get_session),
):
    if data.password != data.confirm_password:
        raise HTTPException(status_code=400, detail="两次输入的密码不一致！")
    
    user_repo = UserRepository(session=session)
    email_exist = await user_repo.email_is_exist(email=str(data.email))
    if email_exist:
        raise HTTPException(status_code=400, detail="邮箱已注册！")

    email_code_repo = EmailCodeRepository(session=session)
    email_code_match = await email_code_repo.check_email_code(email=str(data.email), code=data.code)
    if not email_code_match:
        raise HTTPException(status_code=400, detail="邮箱或验证码错误！")
    
    try:
        await user_repo.create(UserCreateSchema(
            username=data.username,
            email=str(data.email),
            password=data.password,
        ))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"注册失败：{str(e)}")
    
    return ResponseOut()

@router.post('/login', response_model=LoginOut)
async def login(
    data: LoginIn,
    session: AsyncSession = Depends(get_session),
):
    user_repo = UserRepository(session)
    user = await user_repo.get_by_email(email=str(data.email))
    if not user:
        raise HTTPException(status_code=400, detail="邮箱不存在！")
    
    if not user.check_password(str(data.password)):
        raise HTTPException(status_code=400, detail="邮箱或密码错误！")
    
    tokens = auth_handler.encode_login_token(user.id)
    
    user_schema = UserSchema(
        id=user.id,
        username=user.username,
        email=user.email,
        created_at=user.created_at
    )
    
    return LoginOut(
        user=user_schema,
        token=tokens['access_token']
    )
