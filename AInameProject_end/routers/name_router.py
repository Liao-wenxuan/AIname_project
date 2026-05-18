from core.auth import auth_handler
from fastapi import APIRouter, Depends
from schemas.name import NameIn, NameOut
from core.agent import generate_names

router = APIRouter(prefix="/name")


@router.post(path="/", response_model=NameOut)
async def take_names(
    data: NameIn,
    user_id: int = Depends(auth_handler.auth_access_dependency)
):
    name_result = await generate_names(data)
    return NameOut(names=name_result['structured_response'].names)
