# ShrinkIt

ShrinkIt is a Telegram bot for reducing video size before sharing.

## Public Bot:

<a href="https://t.me/nnonymous_bot">
  <img src="bot.jpg" alt="Anonymous Bot" width="150" style="border-radius:150px;">
</a>

## What This Bot Does

- Accepts a video from a Telegram user.
- Resizes the video to 50% of the original dimensions.
- Returns the reduced video back to the user.
- Uses a simple command flow:
  - `/start` to view the welcome message.
  - `/reduce` to start the video reduction flow.

## Compatibility

- **Python version:** 3.11.9 (recommended and tested target for this project)
- **Platform:** Windows, macOS, or Linux
- **Runtime requirement:** `ffmpeg` must be available (installed by `imageio-ffmpeg` for most setups used by `moviepy`)

## Clone And Initialization

### 1. Clone the repository

```bash
git clone https://github.com/AnnonymousBanda/ShrinkIt.git
cd ShrinkIt
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with:

```env
TOKEN=your_telegram_bot_token_here
```

## Run The Bot

```bash
python main.py
```

You should see:

```plaintext
The bot is live
```

## Project Files

- `main.py`: bot handlers and video processing workflow.
- `requirements.txt`: pinned Python dependencies.
- `bot.jpg`: bot image used in this README.

## Notes

- The bot stores temporary local files (`received_video.mp4` and resized output) while processing.
- Ensure your bot token is valid and the bot has permission to receive videos.
