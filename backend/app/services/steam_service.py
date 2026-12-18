import httpx
from app.core.config import STEAM_API_KEY, STEAM_ID

STEAM_API_URL = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"
STEAM_CHECK_URL = "https://api.steampowered.com/IPlayerService/GetSteamLevel/v1/"
STEAM_GAME_ACHIEVEMENTS = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1"
STEAM_ACHIEVEMENTS_SCHEMA = "https://api.steampowered.com/ISteamUserStats/GetSchemaForGame/v2/"
                             

def get_owned_games(steam_id: str):
    params = {
        "key": STEAM_API_KEY,
        "steamid": steam_id,
        "include_appinfo": True,
        "Include_played_free_games": True
    }

    try: 
        response = httpx.get(
            STEAM_API_URL,
            params=params,
            timeout=10.0
        )

        print("steam status:", response.status_code)
        print("steam response:", response.text[:500])

        response.raise_for_status()
        data = response.json() # converts the json response into a dict
        return extract_game_info(data)
        #return response.json()

    except httpx.TimeoutException:
        raise Exception("Request to steam api timed out.")

    except httpx.HTTPStatusError as error:
        raise Exception(f"steam api returned status {error.response.status_code}.")

    except httpx.RequestError:
        raise Exception("Unable to connect to steam api.")

def extract_game_info(data):
    games = []

    for game in data.get("response", {}).get("games", []):
        games.append({
            "appid": game["appid"],
            "name": game["name"],
            "playtime_forever": game.get("playtime_forever", 0) #default to 0 if no playtime
        })

    return games

def get_game_achievements(steam_id: str, appid: int): # gets player achievements from a game
    params = {
        "key": STEAM_API_KEY,
        "steamid": steam_id,
        "appid": appid
    }

    try:
        response = httpx.get(
            STEAM_GAME_ACHIEVEMENTS,
            params=params,
            timeout=10.0
        )

        response.raise_for_status()
        data = response.json()
        
        player_stats = data.get("playerstats", {})

        if not player_stats.get("success"): #this gets the value
            raise Exception("Unable to retrieve player achievements")

        return extract_achievement_info(data)

    except httpx.TimeoutException:
        raise Exception("Request to Steam API timed out.")

    except httpx.HTTPStatusError as error:
        raise Exception(f"Steam API returned status {error.response.status_code}.")

    except httpx.RequestError:
        raise Exception("Unable to connect to Steam API")

def extract_achievement_info(data):
    achievements = []
    game_name = data.get("playerstats", {}).get("gameName")


    for game in data.get("playerstats", {}).get("achievements", []):
        achievements.append({
            "apinname": game["apiname"],
            "achieved": game["achieved"],
            "unlockedtime": game.get("unlocktime", 0)
        })

    return achievements

def get_schema_for_game(appid: int): #gets the actual achievement info from a game
    params = {
        "key": STEAM_API_KEY,
        "appid": appid
    }

    try:
        response = httpx.get(
            STEAM_ACHIEVEMENTS_SCHEMA,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()
        return extract_schema_info(data)

    except httpx.TimeoutException:
        raise Exception("Request to Steam API timed out.")

    except httpx.HTTPStatusError as error:
        raise Exception(f"Steam API returned Status {error.response.status_code}")

    except httpx.RequestError:
        raise Exception("Unable to connect to Steam API")

def extract_schema_info(data): 
    achievements = []

    game_achievements = (
        data.get("game", {})
            .get("availableGameStats", {})
            .get("achievements", [])
    )

    
    for game in game_achievements:
        achievements.append({
            "apinname": game["name"],
            "display_name": game["displayName"],
            "description": game.get("description"),
            "icon": game["icon"]
        })

    return create_achievement_lookup(achievements)

def create_achievement_lookup(game_achievements): # this puts the list of the ach schema into a dict, to make it easier to match the player ach with the game's ach schema
    lookup = {}

    for achievement in game_achievements:
        lookup[achievement["apinname"]] = achievement

    return lookup

def combine_achievements(player_achievements, game_lookup):
    combined = []
    for ach in player_achievements:
        achievements = game_lookup.get(ach["apinname"])

        if achievements is not None:
            achievements = achievements.copy()
            achievements.update(ach)
            combined.append(achievements)

    return combined

def get_combined_achievements(steam_id: str, appid: int):
    player_achievements = get_game_achievements(steam_id, appid)
    game_ach_schema = get_schema_for_game(appid)

    combined_data = combine_achievements(player_achievements, game_ach_schema)

    return combined_data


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

