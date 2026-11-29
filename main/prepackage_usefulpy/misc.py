import json
import psutil

def ralen(var):
    return range(len(var))

def git(user, hub, direct):
    return f"https://raw.githubusercontent.com/{str(user)}/{str(hub)}/refs/heads/main/{str(direct)}"

def process_list(len_or_names='len'):
    if len_or_names == 'len':
        return len(list(psutil.process_iter(['pid', 'name'])))
    else:
        return list(psutil.process_iter(['pid', 'name']))

def js_get(f_name):
    with open (f"{f_name}.json", "r") as file:
        return json.load(file)

# strang = 'hello'
# print(strang[2:len(strang)-1])