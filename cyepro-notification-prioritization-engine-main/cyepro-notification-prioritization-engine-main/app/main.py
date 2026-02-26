from fastapi import FastAPI
from pydantic import BaseModel
from app.decision_engine import decide_notification

app = FastAPI()

class NotificationEvent(BaseModel):
    user_id: str
    event_type: str
    message: str
    priority_hint: int = 0

@app.post("/notify")
def notify(event: NotificationEvent):
    decision, reason = decide_notification(event)
    return {
        "decision": decision,
        "reason": reason
    }