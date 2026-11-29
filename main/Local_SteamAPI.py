import requests
import json
import re
from usefulpy import log

api_key = open('steam_api.txt', 'r').read()
ref_key = open('steam_api-ref.txt', 'r').read()
u_id = open('steam_user.txt', 'r').read()
ref_id = open('steam_user-ref.txt', 'r').read()

steamurl = f"https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/?key={api_key}&steamids={u_id}"

with requests.get(steamurl) as resp:
    resp.raise_for_status()
    content = str(resp.text)
    j_dict = json.loads(content)

# The user of the u_id has to have a game running for the game's ID to print.
    def getGameID():
        try:
            return (str(j_dict['response']['players'][0]['gameid']))
        except:
            return None