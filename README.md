# PawnBit
<a target="_blank" href="https://www.paypal.com/donate/?hosted_button_id=J65KNQYEK88ML">
  <img src="https://img.shields.io/badge/Donate-PayPal-green.svg">
</a>

A bot for chess.com and lichess.org that automatically plays chess for you

Chess.com
![](match_chesscom.gif)

Lichess.org
![](match_lichess.gif)
Note that the mouse is being moved by python

## How to install
1) Clone the repository or just download the repository as a .zip
2) Open a Terminal
3) `cd PawnBit`
4) Windows: `python -m venv venv`
   Linux: `python3 -m venv venv`
5) Windows: `venv\Scripts\pip.exe install -r requirements.txt`
   Linux: `venv/bin/pip3 install -r requirements.txt`

## How to use
1) Open a Terminal
2) `cd PawnBit`
3) Windows: `venv\Scripts\python.exe src\gui.py`
   Linux: `venv/bin/python3 src/gui.py`
4) **NEW:** Click "Auto Download" to automatically download and install Stockfish 17.1
   Alternatively, click "Select Stockfish" to manually select a Stockfish executable you downloaded from https://stockfishchess.org/
5) Click Open Browser. This will open ChromeDriver and load the selected chess website.
6) Navigate to a live match (online or vs bot)
7) Click Start (or press 1)
8) Enjoy

**Note** You can stop the bot at any time by pressing Stop or pressing 2.

## Requirements
- Python 3.8+
- Google Chrome browser installed on your system
- Internet connection (for auto-downloading Stockfish and opening chess websites)

## Currently supports
- Windows/Linux platforms
- Chess.com
- Lichess.org
- Playing vs humans
- Playing vs bots
- **Automatic Stockfish download** - No need to manually download Stockfish anymore!
- Puzzles (with option for non-stop solving):
    - [ ] chess.com
    - [x] lichess.org
- Manual mode (Press or hold 3 to move when enabled)
  An arrow with the best move is also displayed
- Mouseless mode (The moves are made without the mouse moving, also works while the browser is at the background):
    - [ ] chess.com
    - [x] lichess.org
- Bongcloud mode ( ͡° ͜ʖ ͡° )
- Non-stop mode (The bot will play non-stop)
    - [ ] chess.com
    - [x] lichess.org
- Ability to add a fixed amount of mouse latency
- Skill level selection (0-20)
- Depth level selection (1-20)
- Memory (RAM) usage selection
- CPU threads number selection
- Slow Mover option (defaults to 100, 10 &le; Slow Mover &le; 1000)
  lower values will make Stockfish take less time in games, higher values will make it think longer
- Exporting finished games to PGN
- W/D/L, accuracy and material statistics tracking
- Evaluation bar display on the side

## Future features
- Random delays in between moves to simulate human behavior

## Disclaimer
Under no circumstances should you use this bot to cheat in online games or tournaments. This bot was made for educational purposes only.
Using this bot to cheat in online games or tournaments is against the rules of chess.com and will result in a ban.
