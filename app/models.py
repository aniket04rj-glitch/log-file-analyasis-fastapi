
from datetime import datetime
from pydantic import BaseModel


class LogEntry(BaseModel):
    log_id: int
    timestamp: datetime
    level: str
    component: str
    message: str
