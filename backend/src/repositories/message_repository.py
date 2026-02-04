from typing import List, Optional
from datetime import datetime # Import datetime
from sqlmodel import Session, select
from ..models.message import Message
from ..models.conversation import Conversation # For relationship loading

class MessageRepository:
    def __init__(self, session: Session):
        self.session = session

    async def create_message(self, message: Message) -> Message:
        message.created_at = datetime.utcnow()
        message.updated_at = datetime.utcnow()
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    async def get_message(self, message_id: int) -> Optional[Message]:
        return self.session.get(Message, message_id)

    async def get_messages_by_conversation(self, conversation_id: int) -> List[Message]:
        statement = select(Message).where(Message.conversation_id == conversation_id).order_by(Message.created_at)
        return self.session.exec(statement).all()

    async def update_message(self, message: Message) -> Message:
        message.updated_at = datetime.utcnow()
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    async def delete_message(self, message_id: int):
        message = await self.session.get(Message, message_id)
        if message:
            await self.session.delete(message)
            await self.session.commit()