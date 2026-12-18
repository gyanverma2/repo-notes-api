import os

from fastapi import Header, HTTPException


def get_current_user(authorization: str = Header(default="")) -> str:
    token = authorization.removeprefix("Bearer ").strip()
    if not token or token != os.environ.get("APP_TOKEN"):
        raise HTTPException(status_code=401, detail="Sign in first")
    return "owner"
