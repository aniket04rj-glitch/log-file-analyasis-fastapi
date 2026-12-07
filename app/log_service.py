
from pathlib import Path
from collections import Counter
from datetime import datetime

from app.models import LogEntry
from app.log_parser import parse_log_file


LOG_DIRECTORY = Path(__file__).resolve().parent.parent / "logs"


def get_all_logs():
    all_logs = []
    current_id = 1

    if not LOG_DIRECTORY.exists():
        return all_logs

    log_files = sorted(LOG_DIRECTORY.glob("*.log"))

    for file_path in log_files:
        logs = parse_log_file(file_path, current_id)

        all_logs.extend(logs)
        current_id += len(logs)

    return all_logs


def filter_logs(
    logs,
    level=None,
    component=None,
    start_time=None,
    end_time=None
):
    filtered_logs = logs

    if level:
        filtered_logs = [
            log for log in filtered_logs
            if log.level.upper() == level.upper()
        ]

    if component:
        filtered_logs = [
            log for log in filtered_logs
            if log.component.lower() == component.lower()
        ]

    if start_time:
        filtered_logs = [
            log for log in filtered_logs
            if log.timestamp >= start_time
        ]

    if end_time:
        filtered_logs = [
            log for log in filtered_logs
            if log.timestamp <= end_time
        ]

    return filtered_logs


def get_log_by_id(log_id: int):
    logs = get_all_logs()

    for log in logs:
        if log.log_id == log_id:
            return log

    return None


def get_log_statistics():
    logs = get_all_logs()

    level_counts = Counter(
        log.level for log in logs
    )

    component_counts = Counter(
        log.component for log in logs
    )

    return {
        "total_logs": len(logs),
        "logs_by_level": dict(level_counts),
        "logs_by_component": dict(component_counts)
    }
