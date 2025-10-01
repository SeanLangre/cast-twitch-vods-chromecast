import subprocess
import json
import time
import configparser
import sys

# -----------------------------
# Config (Chromecast IP + quality + streamers)
# -----------------------------
config = configparser.ConfigParser()
read_files = config.read("config.ini")
if not read_files:
    print("[ERROR] Could not find config.ini next to this script.")
    sys.exit(1)

QUALITY = config.get("DEFAULT", "QUALITY", fallback="best").strip()
CC_IP = config.get("DEFAULT", "CC_IP", fallback="").strip()
STREAMERS = [s.strip() for s in config.get("DEFAULT", "STREAMERS", fallback="").split(",") if s.strip()]

if not STREAMERS:
    print("[ERROR] No streamers defined in config.ini under DEFAULT → STREAMERS")
    sys.exit(1)

print(f"[INFO] Quality      : {QUALITY}")
print(f"[INFO] Chromecast IP: {CC_IP if CC_IP else '(not set)'}")
print(f"[INFO] Streamers    : {', '.join(STREAMERS)}")

# -----------------------------
# Streamer selection
# -----------------------------
def choose_streamer():
    while True:
        print("Choose a streamer:")
        for i, name in enumerate(STREAMERS, start=1):
            print(f"  {i}. {name}")
        choice = input(f"Enter 1-{len(STREAMERS)}: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(STREAMERS):
            login = STREAMERS[int(choice) - 1]
            print(f"[INFO] Selected: {login}")
            return login
        print("[ERROR] Invalid choice. Try again.\n")

# -----------------------------
# Twitch-dl helper
# -----------------------------
def get_latest_vod(login, vod_type):
    try:
        result = subprocess.run(
            ["twitch-dl", "videos", login, "--type", vod_type, "--limit", "1", "--sort", "time", "--json"],
            capture_output=True,
            text=True,
            check=True
        )
        data = json.loads(result.stdout or "{}")
        videos = data.get("videos", [])
        if videos:
            return f"https://www.twitch.tv/videos/{videos[0]['id']}", videos[0].get("title", "No Title")
    except Exception as e:
        print(f"[WARN] Failed to fetch {vod_type} VOD for {login}: {e}")
    return None, None

# -----------------------------
# VLC Chromecast casting
# -----------------------------
def cast_with_vlc(url):
    if not CC_IP:
        print("[WARN] CC_IP is empty. VLC will start but cannot cast to Chromecast without an IP.")

    print(f"[INFO] Priming VLC for Chromecast...")
    subprocess.Popen([
        "vlc",
        f"--sout=#chromecast{{ip={CC_IP}}}",
        "--demux-filter=demux_chromecast",
        "--play-and-exit",
        "vlc://quit"
    ])
    time.sleep(1)

    print(f"[INFO] Casting {url} to Chromecast {CC_IP or '(no IP)'}...")
    player_args = f'--sout=#chromecast{{ip={CC_IP}}} --demux-filter=demux_chromecast --play-and-exit'
    subprocess.run([
        "streamlink",
        url,
        QUALITY,
        "--player", "vlc",
        "--player-args", player_args,
        "--player-passthrough=hls"
    ])

# -----------------------------
# Main logic
# -----------------------------
def main():
    login = choose_streamer()

    # Try VOD types in order: archive → upload → highlight
    for vod_type in ["archive", "upload", "highlight"]:
        vod_url, title = get_latest_vod(login, vod_type)
        if vod_url:
            print(f"[INFO] Latest VOD: {title}")
            cast_with_vlc(vod_url)
            return

    # Fallback to live stream
    live_url = f"https://www.twitch.tv/{login}"
    print("[WARN] No VOD found, casting live stream...")
    cast_with_vlc(live_url)

if __name__ == "__main__":
    main()
