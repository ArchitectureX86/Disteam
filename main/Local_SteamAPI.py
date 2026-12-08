import requests
import json
from prepackage_usefulpy import log

import os
import sys

CWD = os.path.dirname(os.path.abspath(sys.argv[0]))

api_key = open(f'{CWD}/steam_api.txt', 'r').read()
ref_key = open(f'{CWD}/steam_api-ref.txt', 'r').read()
u_id = open(f'{CWD}/steam_user.txt', 'r').read()
ref_id = open(f'{CWD}/steam_user-ref.txt', 'r').read()

steamurl = f"https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/?key={api_key}&steamids={u_id}"

# The user of the u_id has to have a game running for the game's ID to print.
def getGameID():
    try:
        with requests.get(steamurl) as resp:
            resp.raise_for_status()
        content = str(resp.text)
        j_dict = json.loads(content)
        try:
            return (str(j_dict['response']['players'][0]['gameid']))
        except:
            return None
    except Exception:
        print("Could not reach steam servers, no internet?")