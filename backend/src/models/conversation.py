from datetime import datetime
from typing import Optional, List

from sqlmodel import Field, SQLModel, Relationship


class Conversation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    messages: List["Message"] = Relationship(back_populates="conversation")

    def __setattr__(self, name, value):
        super().__setattr__(name, value)
        if name in ["user_id"] and self.id is not None:
            self.updated_at = datetime.utcnow()
