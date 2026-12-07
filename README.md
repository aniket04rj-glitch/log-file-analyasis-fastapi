
# Log File Analysis API

A REST API built using Python FastAPI to read, parse, filter, and analyze application log files.

## Features

- Read logs from a directory
- Parse tab-separated log files
- Filter logs by level
- Filter logs by component
- Filter logs by date and time range
- Get a specific log using log ID
- Get log statistics
- Pagination support
- Error handling with appropriate HTTP status codes
- Automated testing using Pytest

## Technology Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX

## Project Structure

```text
log-file-analyasis-fastapi/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── log_parser.py
│   ├── log_service.py
│   │
│   └── routes/
│       ├── __init__.py
│       └── logs.py
│
├── logs/
│   └── application.log
│
├── tests/
│   ├── __init__.py
│   └── test_logs.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project:

```bash
cd log-file-analyasis-fastapi
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API health check |
| GET | /logs | Get all logs |
| GET | /logs/stats | Get log statistics |
| GET | /logs/{log_id} | Get log by ID |

## Filtering Examples

Filter by log level:

```text
GET /logs?level=ERROR
```

Filter by component:

```text
GET /logs?component=Payment
```

Filter by date range:

```text
GET /logs?start_time=2025-05-07T10:00:00&end_time=2025-05-07T10:02:00
```

Pagination:

```text
GET /logs?skip=0&limit=2
```

## Run Automated Tests

```bash
python -m pytest -v
```

## Sample Log Format

Each log entry uses tab-separated values:

```text
2025-05-07 10:00:00    INFO    UserAuth    User logged in successfully.
```

## Test Results

All 9 automated tests passed successfully.

## Author

Aniket Jadhav
