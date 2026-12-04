from fastapi import FastAPI
from app.core.config import STEAM_API_KEY

app = FastAPI(
    title="Steam Achievements Assistant",
    description="AI-powered Steam achievements completion planner",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "STEAMAA is running!"}

@app.get("/test")
def test_config():
    if STEAM_API_KEY:
        return {"message": "true"}
    else:
        return {"message": "false"}
