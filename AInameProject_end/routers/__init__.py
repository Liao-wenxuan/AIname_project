from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from dependencies import get_session
from repository import BookRepository, UserRepository
from schemas import BookCreate, BookUpdate, BookResponse, UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/api/books", tags=["books"])

@router.get("/", response_model=list[BookResponse])
async def get_all_books(db: AsyncSession = Depends(get_session)):
    repo = BookRepository(db)
    return await repo.get_all()

@router.get("/{book_id}", response_model=BookResponse)
async def get_book(book_id: int, db: AsyncSession = Depends(get_session)):
    repo = BookRepository(db)
    book = await repo.get_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/", response_model=BookResponse, status_code=201)
async def create_book(book_create: BookCreate, db: AsyncSession = Depends(get_session)):
    repo = BookRepository(db)
    return await repo.create(book_create)

@router.put("/{book_id}", response_model=BookResponse)
async def update_book(book_id: int, book_update: BookUpdate, db: AsyncSession = Depends(get_session)):
    repo = BookRepository(db)
    book = await repo.update(book_id, book_update)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.delete("/{book_id}", response_model=BookResponse)
async def delete_book(book_id: int, db: AsyncSession = Depends(get_session)):
    repo = BookRepository(db)
    book = await repo.delete(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

user_router = APIRouter(prefix="/api/users", tags=["users"])

@user_router.get("/", response_model=list[UserResponse])
async def get_all_users(db: AsyncSession = Depends(get_session)):
    repo = UserRepository(db)
    return await repo.get_all()

@user_router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_session)):
    repo = UserRepository(db)
    user = await repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user_create: UserCreate, db: AsyncSession = Depends(get_session)):
    repo = UserRepository(db)
    
    existing_user = await repo.get_by_username(user_create.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    existing_email = await repo.get_by_email(user_create.email)
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    return await repo.create(user_create)

@user_router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user_update: UserUpdate, db: AsyncSession = Depends(get_session)):
    repo = UserRepository(db)
    user = await repo.update(user_id, user_update)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.delete("/{user_id}", response_model=UserResponse)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_session)):
    repo = UserRepository(db)
    user = await repo.delete(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
