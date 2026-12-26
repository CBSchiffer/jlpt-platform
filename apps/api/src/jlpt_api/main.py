from fastapi import FastAPI

app = FastAPI(title="JLPT Platform")


@app.get("/health/live")
def liveness() -> dict[str, str]:
    """Report only whether this process can serve HTTP."""
    return {"status": "ok"}
