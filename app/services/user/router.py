from fastapi import APIRouter, Query
from jose import JWTError

from app.api.deps import CurrentUserId, DBSession
from app.core.exceptions import UnauthorizedException
from app.core.security import create_access_token, create_refresh_token, decode_token
from app.services.user.schema import (
    LoginRequest,
    RefreshRequest,
    UserCreate,
    UserResponse,
    UserUpdate,
)
from app.services.user.service import UserService
from app.utils.response import ok, paginated

router = APIRouter()


# ── Auth ──────────────────────────────────────────────────────────────────────

@router.post("/auth/register", tags=["Authentication"], status_code=201)
async def register(payload: UserCreate, db: DBSession):
    service = UserService(db)
    user = await service.create(payload)
    return ok(UserResponse.model_validate(user), "User registered successfully")


@router.post("/auth/login", tags=["Authentication"])
async def login(payload: LoginRequest, db: DBSession):
    service = UserService(db)
    user = await service.authenticate(payload.email, payload.password)
    if not user:
        raise UnauthorizedException("Invalid email or password")
    if not user.is_active:
        raise UnauthorizedException("Account is inactive")
    return ok({
        "access_token": create_access_token(user.id),
        "refresh_token": create_refresh_token(user.id),
        "token_type": "bearer",
    }, "Login successful")


@router.post("/auth/refresh", tags=["Authentication"])
async def refresh_token(payload: RefreshRequest):
    try:
        decoded = decode_token(payload.refresh_token)
        if decoded.get("type") != "refresh":
            raise UnauthorizedException("Invalid token type")
        user_id = int(decoded["sub"])
    except (JWTError, ValueError):
        raise UnauthorizedException("Invalid or expired refresh token")
    return ok({
        "access_token": create_access_token(user_id),
        "refresh_token": create_refresh_token(user_id),
        "token_type": "bearer",
    }, "Token refreshed")


# ── Users ─────────────────────────────────────────────────────────────────────

@router.get("/users/me", tags=["Users"])
async def get_me(current_user_id: CurrentUserId, db: DBSession):
    service = UserService(db)
    user = await service.get_by_id(current_user_id)
    return ok(UserResponse.model_validate(user))


@router.patch("/users/me", tags=["Users"])
async def update_me(payload: UserUpdate, current_user_id: CurrentUserId, db: DBSession):
    service = UserService(db)
    user = await service.update(current_user_id, payload)
    return ok(UserResponse.model_validate(user), "Profile updated")


@router.get("/users", tags=["Users"])
async def list_users(
    db: DBSession,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    service = UserService(db)
    users, total = await service.get_all(page=page, size=size)
    return paginated(
        data=[UserResponse.model_validate(u) for u in users],
        total=total,
        page=page,
        size=size,
    )
