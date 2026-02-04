from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, SQLModel # Import SQLModel for ChatRequest/Response
from typing import List

from ...database import get_session
from ..models.message import Message
from ..models.conversation import Conversation
from ..repositories.conversation_repository import ConversationRepository
from ..repositories.message_repository import MessageRepository

router = APIRouter()

class ChatRequest(SQLModel):
    message: str

class ChatResponse(SQLModel):
    response: str
    conversation_history: List[Message]

@router.post("/api/{user_id}/chat", response_model=ChatResponse)
async def chat_endpoint(
    user_id: str,
    request: ChatRequest,
    session: Session = Depends(get_session)
):
    # This is a basic stub.
    # T025: Logic to reconstruct conversation state from DB for the chat endpoint will go here.
    # T026: Integration with OpenAI ChatKit UI will be here.

    conv_repo = ConversationRepository(session)
    msg_repo = MessageRepository(session)

    # Find or create conversation for user
    conversations = await conv_repo.get_conversations_by_user(user_id)
    if not conversations:
        new_conv = Conversation(user_id=user_id)
        conversation = await conv_repo.create_conversation(new_conv)
    else:
        conversation = conversations[0] # Assuming one active conversation per user for now

    # Add user's message to conversation
    user_message = Message(conversation_id=conversation.id, role="user", content=request.message)
    await msg_repo.create_message(user_message)

    # Placeholder for AI response logic
    ai_response_content = f"Echo: {request.message}"
    ai_message = Message(conversation_id=conversation.id, role="assistant", content=ai_response_content)
    await msg_repo.create_message(ai_message)

    # Reconstruct conversation history (T025)
    conversation_history = await msg_repo.get_messages_by_conversation(conversation.id)

    return ChatResponse(
        response=ai_response_content,
        conversation_history=conversation_history
    )