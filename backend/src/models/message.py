from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel, Relationship


class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: Optional[int] = Field(default=None, foreign_key="conversation.id", index=True)
    role: str # e.g., "user", "assistant", "system"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    conversation: Optional[str] = Relationship(back_populates="messages")

    def __setattr__(self, name, value):
        super().__setattr__(name, value)
        if name in ["role", "content"] and self.id is not None:
            self.updated_at = datetime.utcnow()
