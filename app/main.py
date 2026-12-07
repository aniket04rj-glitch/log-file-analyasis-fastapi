
from fastapi import FastAPI

from app.routes.logs import router as logs_router


app = FastAPI(
    title="Log File Analysis API",
    description="REST API for reading, filtering and analyzing log files",
    version="1.0.0"
)


app.include_router(logs_router)


@app.get("/")
def root():
    return {
        "message": "Log File Analysis API is running successfully"
    }
