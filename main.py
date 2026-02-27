from agent_service import agent
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from google.genai import errors as genai_errors
from exceptions import TaskNotFoundError, UnknownFunctionError, MissingAPIKeyError
import uvicorn

app = FastAPI()


@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(UnknownFunctionError)
async def unknown_function_handler(request: Request, exc: UnknownFunctionError):
    return JSONResponse(status_code=500, content={"detail": str(exc)})


@app.exception_handler(MissingAPIKeyError)
async def missing_api_key_handler(request: Request, exc: MissingAPIKeyError):
    return JSONResponse(status_code=500, content={"detail": str(exc)})


@app.exception_handler(genai_errors.ClientError)
async def gemini_client_error_handler(request: Request, exc: genai_errors.ClientError):
    # Map Gemini 4xx errors: 401 Unauthorized → 401, 429 Rate limit → 429, else → 400
    status = getattr(exc, "code", None) or 400
    if status == 401 or "API_KEY" in str(exc).upper() or "UNAUTHORIZED" in str(exc).upper():
        http_status = 401
        detail = "Invalid or missing Gemini API key."
    elif status == 429 or "QUOTA" in str(exc).upper() or "RATE" in str(exc).upper():
        http_status = 429
        detail = "Gemini API rate limit exceeded. Please try again later."
    else:
        http_status = 400
        detail = f"Gemini API client error: {exc}"
    return JSONResponse(status_code=http_status, content={"detail": detail})


@app.exception_handler(genai_errors.ServerError)
async def gemini_server_error_handler(request: Request, exc: genai_errors.ServerError):
    return JSONResponse(status_code=502, content={"detail": "Gemini API is temporarily unavailable. Please try again later."})


@app.exception_handler(Exception)
async def generic_error_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": "An unexpected internal error occurred."})


@app.post("/items/")
async def call_agent(message: str):
    if not message or not message.strip():
        raise HTTPException(status_code=400, detail="Message must not be empty.")
    return {"response": agent(message)}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)