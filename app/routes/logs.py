
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.models import LogEntry
from app.log_service import (
    get_all_logs,
    filter_logs,
    get_log_by_id,
    get_log_statistics
)


router = APIRouter(tags=["Logs"])


@router.get("/logs", response_model=list[LogEntry])
def read_logs(
    level: Optional[str] = None,
    component: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000)
):
    if start_time and end_time and start_time > end_time:
        raise HTTPException(
            status_code=400,
            detail="start_time cannot be greater than end_time"
        )

    logs = get_all_logs()

    filtered_logs = filter_logs(
        logs,
        level=level,
        component=component,
        start_time=start_time,
        end_time=end_time
    )

    return filtered_logs[skip:skip + limit]


@router.get("/logs/stats")
def read_log_statistics():
    return get_log_statistics()


@router.get("/logs/{log_id}", response_model=LogEntry)
def read_log_by_id(log_id: int):

    log = get_log_by_id(log_id)

    if log is None:
        raise HTTPException(
            status_code=404,
            detail="Log not found"
        )

    return log
