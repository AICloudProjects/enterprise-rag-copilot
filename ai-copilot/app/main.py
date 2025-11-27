from fastapi import FastAPI
from app.utils.logging import configure_logging
from app.utils.request_context import RequestContextMiddleware
from app.api import router

configure_logging()

app = FastAPI(title="Azure RAG Copilot")

app.add_middleware(RequestContextMiddleware)

app.include_router(router)
