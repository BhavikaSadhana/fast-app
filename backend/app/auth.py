from fastapi import Header, HTTPException
from app.schemas import UserCreate, UserLogin

# VERY simple in-memory 'database' only for demo/testing
users_db = {}

def register_user(user: UserCreate):
    if user.username in users_db:
        return {"error": "User already exists"}
    users_db[user.username] = user.password
    return {"message": "User registered"}

def login_user(user: UserLogin):
    pw = users_db.get(user.username)
    if pw and pw == user.password:
        # return a very simple token (not secure)
        return f"token-{user.username}"
    return None

def get_token_header(authorization: str = Header(None)):
    # Expect the header to be: Bearer token-<username>
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing Authorization header")
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(status_code=401, detail="Invalid Authorization header")
    return parts[1]

def get_current_user(token: str):
    if not token.startswith("token-"):
        raise HTTPException(status_code=401, detail="Invalid token")
    username = token.split("token-")[1]
    class UserObj:
        def __init__(self, username):
            self.username = username
    return UserObj(username)
