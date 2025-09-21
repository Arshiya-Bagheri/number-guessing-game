"""
Number Guessing Game Package 🎮
===============================

A simple and fun command-line number guessing game with difficulty levels
and persistent score tracking.

Features
--------
- Three difficulty levels: Easy (10 attempts), Medium (7 attempts), Hard (3 attempts).
- Persistent best scores stored in a JSON file.
- Commands for help, scores, and quitting.
- Safe exit handling with keyboard interrupts or 'quit'/'exit'.
- Replay option after each game round.

Usage
-----
You can run the game directly from the package:

    from number_guessing import NumberGuessingGame

    game = NumberGuessingGame()
    game.run()

Or run the module directly:

    python -m number_guessing
"""

__app_name__ = "number-guessing"
__version__ = "1.0.0"
__author__ = "Arshiya Bagheri"
__author_email__ = "arshiyabagheri7@gmail.com"
__description__ = "A simple number guessing game where the computer randomly selects a number and the user has to guess it."
__license__ = "MIT"

# Exit codes
(
    SUCCESS,
    FILE_ERROR,
    JSON_ERROR,
) = range(3)

ERRORS = {
    FILE_ERROR: "File handling error",
    JSON_ERROR: "Invalid JSON format",
}

__all__ = [
    "__app_name__",
    "__version__",
    "__author__",
    "__author_email__",
    "__description__",
    "__license__",
    "SUCCESS",
    "FILE_ERROR",
    "JSON_ERROR",
    "ERRORS",
]