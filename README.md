# Number Guessing Game 🎮

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![CLI](https://img.shields.io/badge/Interface-CLI-green)

A command-line **Number Guessing Game** in Python with difficulty levels, score tracking, and replay functionality. Guess the number between 1 and 100 within limited attempts while tracking your best scores.  

## Inspiration

This project idea was inspired by **[roadmap.sh](https://roadmap.sh/)**.  
You can find the original project idea here: [Number Guessing Game Project](https://roadmap.sh/projects/number-guessing-game).

## Features

- Three difficulty modes:
  - **Easy**: 10 attempts
  - **Medium**: 7 attempts
  - **Hard**: 3 attempts
- Persistent high score tracking stored in a JSON file
- Best scores displayed per difficulty
- Interactive CLI with commands:
  - `start` – Show game introduction
  - `help` – Show available commands
  - `scores` – Show best scores
  - `1`, `2`, `3` – Select difficulty
  - `exit` / `quit` – Exit the game
- Safe exit handling (via `exit`, `quit`, or keyboard interrupt)
- Replay option after finishing a game
- Packaged into an executable using PyInstaller

## Installation

1. Clone the repository:

git clone https://github.com/Arshiya-Bagheri/number-guessing-game.git
cd number_guessing

2. (Optional) Create a virtual environment:

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies (currently only PyInstaller if building exe):

pip install -r requirements.txt

## Usage

Run the CLI game:

python cli.py

### Example Session

Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (7 chances)
3. Hard (3 chances)

Type 'help' for available commands.
```
> 1
You chose Easy
Attempts left: 10
Enter your guess >>> 50
❌ Wrong guess.
Too low! Try a higher number.
Attempts left: 9
Enter your guess >>> 75
❌ Wrong guess.
Too high! Try a lower number.
Attempts left: 8
Enter your guess >>> 63
🎉 Well done! You guessed the number on Easy mode. Nice start!
✅ You guessed the number in 3 attempts.
🌟 New record for Easy!
Play again? (y/n): n
Returning to main menu...
```
### Exiting the Game

You can type `exit` or `quit` anytime, or use `Ctrl+C`/`Ctrl+D`, to safely exit. Scores are saved automatically.

## Project Structure
```
number-guessing-game/        # Root repo folder
│
├─ number_guessing/         # Main Python package
│   ├─ __init__.py
│   └─ cli.py               # Main game logic
│
├─ tests/                   # Test suite
│   ├─ __init__.py
│   └─ test_cli.py
│
├─ .gitignore               # Git ignore file
├─ LICENSE                  # MIT License
├─ README.md                # Project documentation       
└─ requirements.txt         # Python dependencies 
```

## Build Executable

To create a standalone executable for Windows/macOS/Linux:

pyinstaller --onefile cli.py

The exe will appear in the `dist/` folder.  
⚠️ Note: Emojis may not render properly in Windows CMD, so the exe version may look slightly different.

## Contributing

Contributions are welcome! You can:

- Add new features (e.g., custom difficulty levels, multiplayer)
- Improve CLI styling or UX
- Fix bugs or optimize code

Fork the repo and submit a pull request with your changes.

## License

This project is licensed under the **MIT License**. See the LICENSE file for details.

---

Enjoy guessing! 🎯
