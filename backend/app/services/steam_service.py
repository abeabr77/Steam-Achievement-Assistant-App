import httpx
from app.core.config import STEAM_API_KEY

STEAM_API_URL = "https://partner.steam-api.com/IPlayerService/GetOwnedGames/v1/"

def get_owned_games(steam_id: str):
    params = {
        "key": STEAM_API_KEY,
        "steamid": steam_id,
        "include_appinfo": True,
        "Include_played_free_games": True
    }

    response = httpx.get(
        STEAM_API_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()