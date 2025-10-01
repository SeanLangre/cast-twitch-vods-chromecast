# CastTwVods

Cast Twitch VODs and live streams to your Chromecast device directly from the command line.

## Overview

CastTwVods is a Python script that fetches the latest VOD (Video on Demand) from your favorite Twitch streamers and casts it to a Chromecast device using VLC and Streamlink. If no VOD is available, it falls back to the live stream.

## Features

- Select from multiple configured streamers via interactive menu
- Automatically fetches the latest VOD (archive, upload, or highlight)
- Falls back to live stream if no VOD is found
- Casts directly to Chromecast using VLC
- Configurable video quality
- Easy setup with batch file for Windows

## Prerequisites

- Python 3.x
- [VLC Media Player](https://www.videolan.org/vlc/)
- [Streamlink](https://streamlink.github.io/)
- [twitch-dl](https://github.com/ihabunek/twitch-dl)

## Installation

1. Clone or download this repository

2. Run the batch file (Windows):
   ```
   CastTwVodsPython.bat
   ```
   This will automatically:
   - Create a virtual environment
   - Install all required dependencies
   - Run the script

3. **Or** install dependencies manually:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `config.ini` file in the same directory as the script:

```ini
[DEFAULT]
QUALITY = best
CC_IP = 192.168.1.100
STREAMERS = streamer1, streamer2, streamer3
```

### Configuration Options

- **QUALITY**: Video quality (e.g., `best`, `720p`, `480p`, `worst`)
- **CC_IP**: Your Chromecast IP address
- **STREAMERS**: Comma-separated list of Twitch streamer usernames

## Usage

Run the script:
```bash
python CastTwVods.py
```

Or use the batch file:
```
CastTwVodsPython.bat
```

Follow the interactive menu to select a streamer. The script will:
1. Fetch the latest VOD (checking archives, uploads, then highlights)
2. Cast it to your Chromecast
3. Fall back to the live stream if no VOD is found

## How It Works

1. Loads configuration from `config.ini`
2. Presents an interactive menu of configured streamers
3. Uses `twitch-dl` to query the latest VOD
4. Pipes the stream through Streamlink to VLC
5. VLC casts the content to your Chromecast device

## Troubleshooting

- **No Chromecast detected**: Verify the `CC_IP` in your `config.ini` is correct
- **Stream won't play**: Check that VLC and Streamlink are installed and in your PATH
- **VOD not found**: The script will automatically fall back to the live stream

## License

MIT License - see [LICENSE](LICENSE) file for details
