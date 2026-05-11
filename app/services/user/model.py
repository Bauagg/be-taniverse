from sqlalchemy import Boolean, Column, String
from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    email: str = Column(String(255), unique=True, index=True, nullable=False)
    full_name: str = Column(String(255), nullable=False)
    hashed_password: str = Column(String(255), nullable=False)
    is_active: bool = Column(Boolean, default=True, nullable=False)
    is_superuser: bool = Column(Boolean, default=False, nullable=False)
