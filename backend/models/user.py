"""User model."""

from datetime import datetime, UTC
from sqlalchemy import Column, String, DateTime
from sqlalchemy.orm import relationship
import uuid

from .base import Base
from ..enums import RoleEnum


class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), unique=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    role = Column(String(20), default=RoleEnum.USER.value, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(UTC), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))

    messages = relationship("Message", back_populates="sender")
    channel_members = relationship("ChannelMember", back_populates="user")
