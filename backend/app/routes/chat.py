from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chat_service import process_chat

router = APIRouter(
    prefix="/chat",
    tags=["AI Banking Assistant"]
)


class ChatRequest(BaseModel):
    question: str


@router.post("/")
def chat(request: ChatRequest):

    return process_chat(request.question)