from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.core.security import hash_password, verify_password
from app.services.user.model import User
from app.services.user.repository import UserRepository
from app.services.user.schema import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def create(self, payload: UserCreate) -> User:
        if await self.repo.email_exists(payload.email):
            raise ConflictException("Email already registered")

        user = User(
            email=payload.email,
            full_name=payload.full_name,
            hashed_password=hash_password(payload.password),
        )
        return await self.repo.create(user)

    async def get_by_id(self, user_id: int) -> User:
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("User not found")
        return user

    async def get_all(self, page: int = 1, size: int = 20) -> tuple[list[User], int]:
        skip = (page - 1) * size
        return await self.repo.get_all(skip=skip, limit=size)

    async def update(self, user_id: int, payload: UserUpdate) -> User:
        user = await self.get_by_id(user_id)
        if payload.full_name is not None:
            user.full_name = payload.full_name
        if payload.password is not None:
            user.hashed_password = hash_password(payload.password)
        return user

    async def authenticate(self, email: str, password: str) -> User | None:
        user = await self.repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
