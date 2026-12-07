
from datetime import datetime
from pathlib import Path

from app.models import LogEntry


def parse_log_file(file_path: Path, starting_id: int = 1):
    log_entries = []
    current_id = starting_id

    with open(file_path, "r", encoding="utf-8-sig") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.rstrip("\r\n")

            if not line.strip():
                continue

            try:
                parts = line.split("\t", 3)

                if len(parts) != 4:
                    raise ValueError("Invalid log format")

                timestamp_str, level, component, message = parts

                timestamp = datetime.strptime(
                    timestamp_str.strip(),
                    "%Y-%m-%d %H:%M:%S"
                )

                log_entry = LogEntry(
                    log_id=current_id,
                    timestamp=timestamp,
                    level=level.strip().upper(),
                    component=component.strip(),
                    message=message.strip()
                )

                log_entries.append(log_entry)
                current_id += 1

            except ValueError as error:
                print(
                    f"Invalid log at line {line_number}: {error}"
                )

    return log_entries
