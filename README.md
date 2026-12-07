# Disteam
A bridge for Discord and Steam(deck) - for strange situations.
<br>**Made in Python.**

*Currently unusable - v0.3*
<br>v(major version).(minor revision)

## Intended requirements (W.I.P):
Windows, Python.
-# Every single module listed in the code.

# The goal:
The main purpose of this project is to allow one to play a game on their Steamdeck, while having it be detected and **saved** to their Discord profile.

# The basic idea:
You're gaming on your Steamdeck, you can't have Discord drain your battery, and it doesn't work like Native anyway.
<br>On a separate Windows computer (or mini-vm) with Discord, the script catches the current game on your Steam profile (assuming your activity's public),
<br>The script copies and runs a [Dummy-exe](https://github.com/Jeardey/discord-fake-game-launcher) (based on your Steam profile and Steamdeck's current game) that tricks Discord to display and log what you are playing, like native.

Steam profile's game
<br>picked up by Disteam via web requests, fake game is generated and launched
<br>Discord detects that fake game, without needing both Steam and Discord hogging up one device's resources.

For more of a clear idea, look-over [Just-Temmie's Steam Presence](https://github.com/JustTemmie/steam-presence) repo, That uses a temporary Discord presence, This uses more persistent logging via the Dummy games.

# How to (sortof) use:
Remove "-ref" from the end of steam_api and steam_user .txt files in main, and paste your Steam API key and User ID into the respectively named files.
<br>Run Disteam.py in main.

## What's already done
Code in the Disteam.py file that gets every valid Steam game that Discord can detect.
<br>Auto-detection of a profile's gameID
<br>That's about it.

It would be appreciated if you contributed and fixed my horrific code.

**I am willing to make things easier myself if the required modules are too scattered to find, learn or install yourself.**

[Dummy-exe](https://github.com/Jeardey/discord-fake-game-launcher) (core functionality) courtesy of [Jeardey's Discord Fake Game Launcher.](https://github.com/Jeardey/discord-fake-game-launcher).
