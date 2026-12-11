import httpx
from app.core.config import STEAM_API_KEY, STEAM_ID


STEAM_API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"
STEAM_CHECK_URL = "https://api.steampowered.com/IPlayerService/GetSteamLevel/v1/"

def get_owned_games(steam_id: str):
    params = {
        "key": STEAM_API_KEY,
        "steamid": steam_id,
        "include_appinfo": True,
        "Include_played_free_games": True
    }

    print("API key?:", bool(STEAM_API_KEY))
    print("Key length", len(STEAM_API_KEY))
    print("Key is empty:", not bool(STEAM_API_KEY))
    try: 
        response = httpx.get(
            STEAM_API_URL,
            params=params,
            timeout=10.0
        )

        print("steam status:", response.status_code)
        print("steam response:", response.text[:500])

        response.raise_for_status()
        return response.json()

    except httpx.TimeoutException:
        raise Exception("Request to steam api timed out.")

    except httpx.HTTPStatusError as error:
        raise Exception(f"steam api returned status {error.response.status_code}.")

    except httpx.RequestError:
        raise Exception("Unable to connect to steam api.")

def check_steam_key():

    try:
        response = httpx.get(
            STEAM_CHECK_URL,
            params={
                "key": STEAM_API_KEY,
                "steamid": STEAM_ID
            }
        )

        print("steam check status:", response.status_code)
        print("steam check response:", response.text[:500])

        response.raise_for_status()
        return response.json()

    except httpx.TimeoutException:
            raise Exception("Request to steam api timed out.")
    
    except httpx.HTTPStatusError as error:
        raise Exception(f"steam api returned status {error.response.status_code}.")
    
    except httpx.RequestError:
        raise Exception("Unable to connect to steam api.")

