#!/usr/bin/env python3
import subprocess
import json

def run(cmd):
    return subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode().strip()

try:
    players = run(["playerctl", "-l"]).splitlines()

    if not players:
        print(json.dumps({}))
        exit(0)

    # Ưu tiên Spotify trước
    if "spotify" in players:
        player = "spotify"
    else:
        player = players[0]

    status = run(["playerctl", "-p", player, "status"])
    if status != "Playing":
        print(json.dumps({}))
        exit(0)

    artist = run(["playerctl", "-p", player, "metadata", "xesam:artist"])
    title  = run(["playerctl", "-p", player, "metadata", "xesam:title"])

    print(json.dumps({
        "text": f"{artist} - {title}",
        "icon": player   # => spotify / chromium
    }))

except Exception:
    print(json.dumps({}))
