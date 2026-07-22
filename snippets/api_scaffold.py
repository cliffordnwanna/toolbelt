"""
Minimal FastAPI scaffold — use if the task needs an actual HTTP API rather
than a CLI. Deliberately thin: health check + one example route + error
handling shape. Delete what you don't need rather than building on top of
unused surface area.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get("/health")
def health():
    # Smoke-test endpoint — gate feature testing behind a basic "is this
    # thing even up" check first.
    return {"status": "ok"}


class ExampleRequest(BaseModel):
    input_text: str


class ExampleResponse(BaseModel):
    result: str


@app.post("/example", response_model=ExampleResponse)
def example_endpoint(payload: ExampleRequest):
    if not payload.input_text.strip():
        raise HTTPException(status_code=400, detail="input_text cannot be empty")

    # Replace with actual logic
    return ExampleResponse(result=f"processed: {payload.input_text}")


# Run with: uvicorn snippets.api_scaffold:app --reload --port 8000
