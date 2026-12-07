from time import sleep
import requests
import pathlib
import subprocess
import psutil as psu
import json
from pprint import pprint
import Local_SteamAPI as steam
from prepackage_usefulpy import log
import os
import stat
import shutil
import sys

# For file permission issues
def remove_readonly(func, path, excinfo):
    os.chmod(path, stat.S_IWRITE)
    func(path)

# Sanitize executable names
def sanitize(txt):
    spec = list('\/:*?"<>|')
    txt = list(txt)
    for n in range(len(txt)):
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

def ralen(x):
    return range(len(x))

link = 'https://discord.com/api/v10/applications/detectable'
glcache = []

# Debug variable, should be 1 by default,
# otherwise 0 so it doesn't remake the-
# -json files on every test-run.
full_rewrite = 0

# Debug / clear out Games folder.
clean = 1

# NEEDS FIXING
if clean == 1:
    if p(f'{CWD}/Games').exists():
        for i in p(f'{CWD}/Games').iterdir():
            shutil.rmtree(i, onerror=remove_readonly)
        log.add("Cleaned / cleared out Games folder")
    else:
        print("Could not find Games folder.")

# Arbitrary GameID for debugging, using peggle for it's filepath structure as an example.
debug_gameid = '3480'

log.add('Started script, checking/making files..')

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

# for root, dirs, files in p(r"Games").walk():
#     gameslist.append(f'{root}, {dirs}, {files}')


if full_rewrite == 1:
    log.add("Started script and rewrote/refreshed core files.")
else:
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

def steampath(x):
    parents = {}
    game = []
    n = 0
    parents[n] = str(glcache[validgames['steam'][x]]['id'])
    n += 1
    readout = []
    print(glcache[validgames['steam'][x]]['executables'])
    steampath = glcache[validgames['steam'][x]]['executables'][0]['name']
    for i in steampath:
        if i != '/':
            readout.append(i)
        else:
            parents[n] = "".join(readout)
            n+=1
            readout = []
    half_path = "/".join(parents.values())
    game = "".join(readout)
    fullpath = "/".join(parents.values()) + '/' + game
    fullpath2 = ["/".join(parents.values()), game]
    fullpath2[1] = sanitize(fullpath2[1])
    return fullpath2

def makegame(x):
    fullpath = steampath(x)
    if not p(f'{CWD}/Games/{fullpath[0]}').exists():
        p(f'{CWD}/Games/{fullpath[0]}').mkdir(parents=True)
        log.add(f'Created path "Games/{fullpath[0]}".')
    if not p(f'{CWD}/Games/{'/'.join(fullpath)}').exists() and not p(f'{CWD}/Games/{fullpath[0]}/DummyGame.exe').exists():
        shutil.copytree(f'{CWD}/DummyGame', f'{CWD}/Games/{fullpath[0]}', dirs_exist_ok=True)
        log.add(f'Successfully copied DummyGame')
        p(f'{CWD}/Games/{fullpath[0]}/DummyGame.exe').rename(f'{CWD}/Games/{"/".join(fullpath)}')
        log.add(f'Successfully renamed DummyGame.exe to {fullpath[1]}')
    return fullpath

def start(id):
    Exists = None
    procparty = {}
    while True:
        if id != None:
            game = makegame(id)
            for i in psu.process_iter():
                if i.name() == game[1]:
                    Exists = True
                    break
                else:
                    Exists = False
            if not Exists:
                procparty[len(procparty)] = subproc.Popen(f"{CWD}/Games/{'/'.join(game)}")
        else:
            log.add("No game active, waiting for active game...")
            # invalid code
            # for i in procparty:
            #     i.terminate()
            #     i.wait()
        id = None
        sleep(5)

start('440')

# for root, dirs, files in p(r"Games").walk():
#     gameslist.append(f'{root}, {dirs}, {files}')