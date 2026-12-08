###### Most commit details are Copilot generated.

# Disteam
A bridge for Discord and Steam(deck) - for strange situations.
<br>**Made in Python.**
<br>**Windows and Python required.**

*Usable as 0f v1.0!*
<br>v(major version).(minor revision)

# The goal
The main purpose of this project is to allow a person to play a game on their Steamdeck (or any non-windows machine), while having it be detected and **saved** to their Discord profile.
<br><br> *You still need a windows machine or windows vm, sorry.*
<br> *But a similar github repo uses the same idea of a separate machine,<br>so don't be surprised.*

# The basic idea
You're gaming on your Steamdeck (or Linux machine), you can't have Discord drain your battery, and it doesn't work like Native anyway (It doesn't get logged to your Discord profile),
<br> So on a separate Windows computer (or mini-vm) with Discord, the script catches the current game on your Steam profile (assuming your activity is public),
<br> And the script copies then runs a Dummy-exe (based on your Steam profile's 'playing' game) that tricks Discord to display and log what you are playing, like native.
<br> *This is based on the idea of [Jeardey's Discord Fake Game Launcher](https://github.com/Jeardey/discord-fake-game-launcher).*

Steam profile's game <br> picked up by Disteam via web requests, fake game is generated and launched <br> Discord detects that fake game, without needing both Steam and Discord hogging up one device's resources (or having your performance tanked by Windows bloat).

This is different from [Just-Temmie's Steam Presence](https://github.com/JustTemmie/steam-presence) repo, which uses a temporary Discord rich-presence. Disteam uses more persistent logging via the Dummy games.

# How to (sortof) use
Clone, Remove "-ref" from the end of the steam_api and steam_user .txt files in main, and paste your Steam API key and User ID into the respectively named files.

Run the 'Run.bat' file in main as admin, and leave it alone. To cancel, close the batch file and dummy games manually.
<br><br>***THE CODE IS HORRIFFIC AND MAY EAT UP YOUR RAM IN A MILLISECOND***,<br>*Otherwise it just works fine.*

That's about it.

It would be appreciated if you contributed and fixed my horrific code.

**I am willing to better-explain the code and idea over text convo. I suck at communicating in most situations.**

Dummy-exe (core functionality) courtesy of [Jeardey's Discord Fake Game Launcher](https://github.com/Jeardey/discord-fake-game-launcher).

# Version tracking

### *Latest concern*
fix the horrible debugging methods within the code,
<br>the script inexplicably creates duplicate Games and json files in Disteam and Disteam/main directories, despite the intention to only perform Disteam/main.

### v1.0
The script is usable! The code is janky as all hell, but "it works on my machine!"

### v0.3
Add a sanatize function to fix issues with invalid filenames on Windows.

### v0.2
Semi-manage game launching autonamously.

### v0.1
Detect a an active Steam profile's current game, and make a fake app for it.
