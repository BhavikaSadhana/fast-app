from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app import auth, schemas

app = FastAPI(title="FastAPI Auth Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/register")
def register(user: schemas.UserCreate):
    res = auth.register_user(user)
    if "error" in res:
        raise HTTPException(status_code=400, detail=res["error"])
    return res

@app.post("/login")
def login(user: schemas.UserLogin):
    token = auth.login_user(user)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token}

@app.get("/dashboard")
def dashboard(token: str = Depends(auth.get_token_header)):
    user = auth.get_current_user(token)
    return {"message": f"Welcome {user.username} to dashboard!"}
