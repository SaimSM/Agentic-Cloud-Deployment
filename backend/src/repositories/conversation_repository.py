from typing import List, Optional
from datetime import datetime # Import datetime
from sqlmodel import Session, select
from ..models.conversation import Conversation

class ConversationRepository:
    def __init__(self, session: Session):
        self.session = session

    async def create_conversation(self, conversation: Conversation) -> Conversation:
        conversation.created_at = datetime.utcnow()
        conversation.updated_at = datetime.utcnow()
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    async def get_conversation(self, conversation_id: int) -> Optional[Conversation]:
        return self.session.get(Conversation, conversation_id)

    async def get_conversations_by_user(self, user_id: str) -> List[Conversation]:
        statement = select(Conversation).where(Conversation.user_id == user_id)
        return self.session.exec(statement).all()

    async def update_conversation(self, conversation: Conversation) -> Conversation:
        conversation.updated_at = datetime.utcnow()
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    async def delete_conversation(self, conversation_id: int):
        conversation = await self.session.get(Conversation, conversation_id)
        if conversation:
            await self.session.delete(conversation)
            await self.session.commit()