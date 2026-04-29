from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from config import settings
from core.rag import load_knowledge
from orchestrator import Orchestrator

app = FastAPI(title=settings.app_name, version="1.0.0")
orchestrator = Orchestrator()


class RunRequest(BaseModel):
    user_id: str = Field(..., examples=["u1001"])
    query: str = Field(..., examples=["客户想了解山区吊运无人机，预算30万左右，需要高载重。"])


class WeComRequest(BaseModel):
    user: str = Field("default")
    content: str


class FeedbackRequest(BaseModel):
    data_text: str


@app.on_event("startup")
def startup_event() -> None:
    load_knowledge()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/")
def root() -> dict:
    return {"message": "multi_agent_uav_ops is running"}


@app.post("/run")
def run(req: RunRequest) -> dict:
    return orchestrator.run_pipeline(user_id=req.user_id, query=req.query)


@app.post("/wecom")
def wecom(req: WeComRequest) -> dict:
    reply = orchestrator.sales_agent.run(user_id=req.user, customer_msg=req.content)
    return {"reply": reply}


@app.post("/feedback")
def feedback(req: FeedbackRequest) -> dict:
    return {"analysis": orchestrator.feedback(req.data_text)}
