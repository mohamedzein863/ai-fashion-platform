from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.modules.users.model import User
from app.modules.users.repository import UserRepository
from app.modules.users.schema import UserCreate


class UserService:

    @staticmethod
    def create_user(
        db: Session,
        user_data: UserCreate,
    ) -> User:

        if UserRepository.get_by_email(db, user_data.email):
            raise ValueError("Email already exists")

        if UserRepository.get_by_username(db, user_data.username):
            raise ValueError("Username already exists")

        user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
        )

        return UserRepository.create(db, user)