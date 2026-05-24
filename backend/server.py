from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import uuid
from datetime import datetime
from agent import run_agent

app = FastAPI(title="Closira Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

sessions: dict[str, dict] = {}


class MessageRequest(BaseModel):
    session_id: str | None = None
    message: str


class SessionResponse(BaseModel):
    session_id: str
    stage: str
    message: str
    escalation: dict
    collected: dict
    timestamp: str


@app.post("/chat", response_model=SessionResponse)
def chat(req: MessageRequest):
    sid = req.session_id or str(uuid.uuid4())

    if sid not in sessions:
        sessions[sid] = {
            "history": [],
            "log": [],
            "collected": {},
            "escalated": False,
        }

    session = sessions[sid]

    if session["escalated"]:
        raise HTTPException(status_code=400, detail="Session already escalated to human agent.")

    session["history"].append({"role": "user", "content": req.message})

    try:
        result = run_agent(session["history"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

    session["history"].append({"role": "assistant", "content": json.dumps(result)})

    if result.get("collected"):
        session["collected"].update(result["collected"])
    result["collected"] = session["collected"]

    if result.get("escalation", {}).get("triggered"):
        session["escalated"] = True
        session["log"].append({
            "event": "ESCALATION",
            "reason": result["escalation"].get("reason"),
            "timestamp": datetime.utcnow().isoformat(),
        })

    session["log"].append({
        "event": result.get("stage"),
        "user": req.message,
        "agent": result.get("message"),
        "timestamp": datetime.utcnow().isoformat(),
    })

    return SessionResponse(
        session_id=sid,
        stage=result.get("stage", "FAQ_ANSWERING"),
        message=result.get("message", ""),
        escalation=result.get("escalation", {"triggered": False, "reason": None}),
        collected=session["collected"],
        timestamp=datetime.utcnow().isoformat(),
    )


@app.get("/session/{session_id}/log")
def get_log(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"session_id": session_id, "log": sessions[session_id]["log"]}


@app.get("/health")
def health():
    return {"status": "ok"}
