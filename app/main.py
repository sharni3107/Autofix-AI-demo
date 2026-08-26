from fastapi import FastAPI
from app.routes.users import create_user

app = FastAPI(title="AutoFix Demo API")


@app.post("/api/users")
def create_user_endpoint(username: str):
    return create_user(username)
