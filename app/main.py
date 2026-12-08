import os
import pwd
from fastapi import FastAPI

app = FastAPI(title="lab-restricted-api")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/info")
def info():
    uid = os.getuid()
    user = pwd.getpwuid(uid).pw_name
    secret_present = os.path.exists("/run/secrets/api_token")
    return {
        "uid": uid,
        "user": user,
        "secret_mounted": secret_present,
        "backend_url": os.getenv("BACKEND_URL", "none"),
    }
