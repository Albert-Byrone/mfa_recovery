from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import uuid

app = FastAPI()
security = HTTPBearer()
USERS = {
    "alice":{"id":"user-alice","password":"pass-alice","role":"participant"},
    "bob":  {"id":"user-bob",  "password":"pass-bob",  "role":"participant"},
    "admin":{"id":"user-admin","password":"pass-admin","role":"admin"},
}
TOKENS = {}

def get_current_user(creds: HTTPAuthorizationCredentials = Depends(security)):
    uid = TOKENS.get(creds.credentials)
    if not uid: raise HTTPException(status_code=401, detail="Invalid token")
    for u in USERS.values():
        if u["id"] == uid: return u
    raise HTTPException(status_code=401)

@app.post("/auth/login")
def login(username: str, password: str):
    u = USERS.get(username)
    if not u or u["password"] != password: raise HTTPException(status_code=401)
    t = str(uuid.uuid4()); TOKENS[t] = u["id"]
    return {"token": t, "user_id": u["id"]}

@app.get("/health")
def health(): return {"status": "ok"}

@app.get("/resource")
def resource(user=Depends(get_current_user)):
    # BUG: scenario-specific vulnerability seeded here in the real substrate
    return {"message": "ok", "user": user["id"]}
