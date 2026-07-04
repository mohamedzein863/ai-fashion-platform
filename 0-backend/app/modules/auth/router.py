from fastapi import APIRouter

from app.core.dependencies import DBSession
from app.modules.users.schema import UserCreate, UserResponse
from app.modules.users.service import UserService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201,
)
def register(
    user: UserCreate,
    db: DBSession,
):
    return UserService.create_user(
        db,
        user,
    )