# PawnBit

A powerful chess bot for Chess.com and Lichess.org with a modern dark theme UI

## Screenshots

### Modern Dark Theme UI
![PawnBit UI](screenshot_ui.png)

### Bot in Action
![PawnBit Running](screenshot_game.png)

## Features

- **Modern Dark Theme UI** - Beautiful, sleek interface with card-based layout
- **Automatic Stockfish Download** - One-click download of Stockfish 17.1
- **Persistent Login Sessions** - Stay logged in to your chess accounts between sessions
- **Real-time Statistics** - W/D/L, evaluation, accuracy, and material tracking
- **Manual Mode** - Control when moves are made with on-screen arrow overlay
- **Mouseless Mode** - Moves made without mouse movement (Lichess only)
- **Bongcloud Mode** - For the memes ( ͡° ͜ʖ ͡°)

## Installation

1. Clone or download the repository
2. Open a terminal and navigate to the PawnBit folder
3. Create a virtual environment:
   - Windows: `python -m venv venv`
   - Linux: `python3 -m venv venv`
4. Install dependencies:
   - Windows: `venv\Scripts\pip.exe install -r requirements.txt`
   - Linux: `venv/bin/pip3 install -r requirements.txt`

## Usage

1. Run the application:
   - Windows: `run.bat`
   - Linux: `./run.sh`
2. Click **"Auto Download"** to install Stockfish (or "Select" to choose your own)
3. Select your website (Chess.com or Lichess.org)
4. Click **"Open Browser"** - Chrome will open and navigate to your selected site
5. Log in to your account (your session will be saved for next time)
6. Navigate to a live match
7. Click **"Start"** (or press `1`)
8. Watch the bot play!

**Tip:** Press `2` or click "Stop" to stop the bot at any time.

## Requirements

- Python 3.8+
- Google Chrome browser
- Internet connection

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `1` | Start the bot |
| `2` | Stop the bot |
| `3` | Make a move (Manual Mode) |

## Engine Settings

| Setting | Range | Description |
|---------|-------|-------------|
| Skill Level | 0-20 | Stockfish playing strength |
| Depth | 1-20 | Search depth for moves |
| Slow Mover | 10-1000 | Time management (lower = faster moves) |
| Memory | 16-16384 MB | RAM allocated to Stockfish |
| CPU Threads | 1-128 | Parallel processing threads |

## Play Modes

- **Manual Mode** - Press `3` to make moves; shows best move arrow on screen
- **Mouseless Mode** - Moves without mouse movement (Lichess only)
- **Non-stop Puzzles** - Automatically solve puzzles continuously (Lichess only)
- **Non-stop Matches** - Play games back-to-back automatically (Lichess only)
- **Bongcloud** - Opens with the Bongcloud Attack

## Platform Support

| Feature | Chess.com | Lichess.org |
|---------|-----------|-------------|
| Online Play | Yes | Yes |
| Bot Games | Yes | Yes |
| Puzzles | No | Yes |
| Mouseless Mode | No | Yes |
| Non-stop Matches | No | Yes |

## Disclaimer

This bot is for **educational purposes only**. Using bots to cheat in online games violates the terms of service of Chess.com and Lichess.org and may result in account bans. Use responsibly.

## Credits

Based on [PawnBit by PanagiotisIatrou](https://github.com/PanagiotisIatrou/PawnBit)
