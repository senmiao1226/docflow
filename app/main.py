from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="DocFlow API", description="API for DocFlow application", version="1.0.0")

@app.get("/health", summary="Health Check", description="Check the health of the API.")
def health_check() -> dict[str, str]:
    """
    Health check endpoint to verify that the API is running.

    Returns:
        dict: A dictionary containing the status and current UTC time.
    """
    return {"status": "ok", 
            "service": "DocFlow API",
            "version": app.version,
            "timestamp": datetime.now(timezone.utc).isoformat()}