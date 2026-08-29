from fastapi import FastAPI

from app.autofix_integration import AutoFixLoggingMiddleware
from app.routes.users import create_user


app = FastAPI(title="AutoFix Demo API")

app.add_middleware(AutoFixLoggingMiddleware)


@app.post("/api/users")
def create_user_endpoint(username: str):
    return create_user(username)