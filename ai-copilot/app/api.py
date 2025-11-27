from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.get("/healthz")
def health():
    return {"status": "ok"}

@router.get("/readyz")
def readiness():
    return {"ready": True}

@router.post("/chat")
def chat(req: ChatRequest):
    # stub for future RAG logic
    return ChatResponse(
        request_id="placeholder",
        output="Hello! Backend is running.",
        usage={"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    )
