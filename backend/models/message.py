"""Message model."""

from datetime import datetime, UTC
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from .base import Base
from ..enums import MessageStatus


class Message(Base):
    __tablename__ = "messages"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    channel_id = Column(String(36), ForeignKey("channels.id"), nullable=False, index=True)
    sender_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    content = Column(String, nullable=False)
    status = Column(String(20), default=MessageStatus.SENT.value, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(UTC), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))

    channel = relationship("Channel", back_populates="messages")
    sender = relationship("User", back_populates="messages")
