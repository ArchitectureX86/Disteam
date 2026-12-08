from time import sleep
import local_modules.requests as requests
import local_modules.psutil as psu
import pathlib
import subprocess
import json
import Local_SteamAPI as steam
from prepackage_usefulpy import log
import os
import stat
import shutil
import sys

def ralen(x):
    return range(len(x))

# For file permission issues
def remove_readonly(func, path, excinfo):
    os.chmod(path, stat.S_IWRITE)
    func(path)

# Sanitize executable names
def sanitize(txt):
    spec = list('\/:*?"<>|')
    txt = list(txt)
    for n in ralen(txt):
        try:
            for char2 in spec:
                if txt[n] == char2:
                    txt.pop(n)
        except Exception:
            print('out of range')
            break
    result = "".join(txt)
    return result

CWD = os.path.dirname(os.path.abspath(sys.argv[0]))

subproc = subprocess

pl = pathlib
p = pl.Path

r = requests
j = json

link = 'https://discord.com/api/v10/applications/detectable'
glcache = []

# Debug variable, should be 1 by default,
# otherwise 0 so it doesn't remake the-
# -json files on every test-run.
full_rewrite = 0

# Debug / clear out Games folder.
clean = 1

# inethical (soft deprecated method 'rmtree' and 'onerror')
if clean == 1:
    if p(f'{CWD}/Games').exists():
        try:
            for i in p(f'{CWD}/Games').iterdir():
                shutil.rmtree(i, onerror=remove_readonly)
            log.add("Cleaned / cleared out Games folder")
        except Exception:
            print("Failed to clean subdirectories.")
    else:
        print("Could not find Games folder.")

# Arbitrary GameID for debugging, using peggle for it's filepath structure as an example.
debug_gameid = '3480' # 440(tf2), 1840(sfm),

log.add('Started script, checking/making files..')

# Deletes and rebuilds the filepaths if full_rewrite is 1
if full_rewrite == 1 or not p("GamesList.json").exists() or not p("GamesLists_Pretty.json").exists():
    raw_content = r.get(link).content
    with open("GamesList.json", 'w') as f:
        content = j.loads(raw_content)
        content = j.dumps(content)
        f.write(f"{content}")
        f.close
    with open("GamesList_Pretty.json", 'w') as f:
        pretty = j.dumps(j.loads(raw_content), indent=2)
        f.write(f"{pretty}")
        f.close
    content = None
    pretty = None
    glcache = j.loads(raw_content)
    raw_content = None
    log.add("Rebuilt filepaths and refreshed data")
else:
    try:
        with open("GamesList.json", 'r') as f:
            glcache = f
            f.close
    except Exception:
        print('Failed to load GamesList.json into memory-cache.')

if not p("Games").exists():
    p("Games").mkdir()

# General games and steam-specific games.
# To look up game directly, by looking at the ID,
# and it's related list number in the gameslist.
validgames = {'general': {}, 'steam': {}}

log.add("Started script and attempting to load important data into memory-cache.")

for n in ralen(glcache):
    for id in ralen(glcache[n]['third_party_skus']):
        if glcache[n]['third_party_skus'][id]['distributor'] == 'steam':
            validgames['steam'][glcache[n]['third_party_skus'][id]['id']] = n
log.add(f"Mapped {len(validgames['steam'])} valid steam games into memory")

# Testing code / reading games by number, id, or active user.
#############################################################
# log.add('Random steamgame location in gameslist by id: ' + str(validgames['steam']['440']), 1)
# log.add('Same steamgame by corresponding number:', 1)
# pprint(glcache[11])

# log.add('Steamgame from an active user:', 3)
# pprint(validgames['steam'][steam.getGameID()])

# log.add('Last test with active user ID:')
# pprint(glcache[validgames['steam'][steam.getGameID()]])


# gets the steam-game directory structure from discord's database
def steampath(x):
    parents = {}
    game = []
    n = 0
    parents[n] = str(glcache[validgames['steam'][x]]['id'])
    n += 1
    readout = []
    # print(glcache[validgames['steam'][x]]['executables'])
    steampath = glcache[validgames['steam'][x]]['executables'][0]['name']
    for i in steampath:
        if i != '/':
            readout.append(i)
        else:
            parents[n] = "".join(readout)
            n+=1
            readout = []
    game = "".join(readout)
    fullpath = ["/".join(parents.values()), game]
    fullpath[1] = sanitize(fullpath[1])
    return fullpath

# if the game doesn't exist, make the directories and dummy exe
# with the directory data from steampath
def makegame(x):
    gamepath = steampath(x)
    if not p(f'{CWD}/Games/{gamepath[0]}').exists():
        p(f'{CWD}/Games/{gamepath[0]}').mkdir(parents=True)
        log.add(f'Created path "Games/{gamepath[0]}".')
    if not p(f'{CWD}/Games/{"/".join(gamepath)}').exists() and not p(f'{CWD}/Games/{gamepath[0]}/DummyGame.exe').exists():
        shutil.copytree(f'{CWD}/DummyGame', f'{CWD}/Games/{gamepath[0]}', dirs_exist_ok=True)
        log.add(f'Successfully copied DummyGame')
        p(f'{CWD}/Games/{gamepath[0]}/DummyGame.exe').rename(f'{CWD}/Games/{"/".join(gamepath)}')
        log.add(f'Successfully renamed DummyGame.exe to {gamepath[1]}')
    return gamepath

# the actual script / loop
def start(debug = False):
    if debug == True:
        id = debug_gameid
    else:
        id = steam.getGameID()
    procparty = []
    procopen = {}
    while True:
        if id != None:
            game = makegame(id)
            for exe in psu.process_iter():
                if exe.name() == game[1]:
                    procopen[game[1]] = True
                    break
                else:
                    procopen[game[1]] = False
            if procopen[game[1]] != True:
                subproc.Popen(f"{CWD}/Games/{'/'.join(game)}")
                procparty.append(game[1])
            for exe in ralen(procparty):
                if procparty[exe-1] != game[1]:
                    subproc.call(f"TASKKILL /F /IM {procparty[exe-1]}")
                    procparty.pop(exe-1)
        else:
            log.add("No game active, waiting for active game...")
            for exe in ralen(procparty):
                subproc.call(f"TASKKILL /F /IM {procparty[exe-1]}")
                procparty.pop(exe-1)
        sleep(5)

# Start the loop.
start(True)