from fastapi import FastAPI
from app.core.config import STEAM_API_KEY
from app.services.steam_service import get_owned_games, check_steam_key, check_achievements


app = FastAPI(
    title="Steam Achievements Assistant",
    description="AI-powered Steam achievements completion planner",
    version="1.0.0"
)

steam_id = "76561199000574441"
appid = 1174180



@app.get("/steam/games/{steam_id}")
def get_games():
    games = get_owned_games(steam_id)
    print(games)
    return games

@app.get("/steam/achievements/{steam_id}/{appid}")
def get_achievements():
    achievements = check_achievements(steam_id, appid)
    return achievements

@app.get("/check/")
def check_key():
    result = check_steam_key()
    return result
    

@app.get("/")
def root():
    return {"message": "STEAMAA is running!"}

@app.get("/test")
def test_config():
    if STEAM_API_KEY:
        return {"message": "true"}
    else:
        return {"message": "false"}
