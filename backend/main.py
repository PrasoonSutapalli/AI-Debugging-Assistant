from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.rag_service import debug_error

app = FastAPI(
    title="AI Debugging Assistant"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DebugRequest(BaseModel):
    error: str

@app.get("/")
def home():

    return {
        "message":
        "AI Debugging Assistant API Running"
    }

@app.post("/debug")
def debug(
    request: DebugRequest
):

    return debug_error(
        request.error
    )