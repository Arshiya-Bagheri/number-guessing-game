"""
Number Guessing Game 🎮
-----------------------

This is a command-line number guessing game with difficulty levels, score tracking,
and replay functionality. The player selects a difficulty level, then tries to guess
the number between 1 and 100 within the allowed number of attempts.

Features:
- Three difficulty modes: Easy (10 tries), Medium (7 tries), Hard (3 tries).
- Persistent score tracking (stored in JSON file).
- Best scores saved and displayed for each difficulty.
- Interactive CLI with commands (`start`, `help`, `scores`, `exit`).
- Safe exit handling (via "exit"/"quit" or keyboard interrupt).
- Support for replay after finishing a game.

The project can be packaged into an executable for distribution.
Useful as a beginner-friendly Python project.
"""

import random
import os
import json
from typing import Dict, Optional, cast


class NumberGuessingGame:
    """
    A number guessing game with difficulty levels and persistent high score tracking.
    Scores are stored in a JSON file and updated when a player beats their best record.
    """

    def __init__(self, filename: str = "scores.json"):
        """
        Initialize the game.
        
        Args:
            filename (str): Path to the JSON file where scores will be stored.
        """
        self.filename = filename
        # Load scores into memory (Easy/Medium/Hard), ensuring type consistency
        self.scores = cast(Dict[str, Optional[int]], self.load_scores())

    # ------------------------------------------------------------------
    # FILE HANDLING
    # ------------------------------------------------------------------
    def load_scores(self):
        """
        Load scores from the JSON file.

        Behavior:
        - If the file does not exist → create a new one with empty scores.
        - If the file exists but is corrupted → reset to empty.
        - Always ensures "Easy", "Medium", and "Hard" keys exist.

        Returns:
            dict: Difficulty levels mapped to best scores (or None if not set).
        """
        if not os.path.exists(self.filename):
            print(f"[INFO] {self.filename} not found. Creating a new one.")
            data = {"Easy": None, "Medium": None, "Hard": None}
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            return data

        with open(self.filename, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                # Ensure all difficulties exist
                for key in ["Easy", "Medium", "Hard"]:
                    if key not in data:
                        data[key] = None
                return data
            except json.JSONDecodeError:
                # If JSON is invalid, reset the file
                print(f"[WARN] {self.filename} is corrupted. Resetting.")
                data = {"Easy": None, "Medium": None, "Hard": None}
                with open(self.filename, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4)
                return data

    def save_scores(self) -> None:
        """
        Save the current scores back to the JSON file.
        """
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.scores, f, indent=4)

    # ------------------------------------------------------------------
    # COMMAND IMPLEMENTATIONS
    # ------------------------------------------------------------------
    def show_start(self) -> None:
        """
        Display the game introduction and difficulty options.
        """
        print("Welcome to the Number Guessing Game!")
        print("I'm thinking of a number between 1 and 100.\n")

        print("Please select the difficulty level:")
        print("1. Easy (10 chances)")
        print("2. Medium (7 chances)")
        print("3. Hard (3 chances)")
        
        print("\nType 'help' for available commands.")

    def show_help(self) -> None:
        """
        Display all available commands to the player.
        """
        print("\n👉 Available commands:")
        print("  start                       Show the game introduction")
        print("  help                        Show the help message")
        print("  1                           Easy")
        print("  2                           Medium")
        print("  3                           Hard")
        print("  scores                      Show best scores per difficulty")
        print("  quit / exit                 Exit the program\n")

    def show_scores(self) -> None:
        """
        Display best scores per difficulty from the score file.
        """
        print("\n📊 Best Scores:")
        for diff, score in self.scores.items():
            if score is None:
                print(f"  {diff}: No score yet")
            else:
                print(f"  {diff}: {score} attempts")
        print()

    def handle_guessing(self, difficulty: int) -> None:
        """
        Handle the guessing logic for the selected difficulty.

        Args:
            difficulty (int): Difficulty level (1=Easy, 2=Medium, 3=Hard).
        """
        # Map difficulty choice to settings
        if difficulty == 1:
            difficulty_name = "Easy"
            attempts_allowed = 10 
            congrats = "🎉 Well done! You guessed the number on Easy mode. Nice start!"     
        elif difficulty == 2:
            difficulty_name = "Medium"
            attempts_allowed = 7
            congrats = "🔥 Great job! You cracked the number on Medium difficulty. Impressive!"
        elif difficulty == 3:
            difficulty_name = "Hard"
            attempts_allowed = 3
            congrats = "🏆 Incredible! You guessed the number on Hard mode. That’s a real challenge!"

        # Outer loop → allows replay without going back to main menu
        while True:
            print(f"\nYou chose {difficulty_name}")
            number = random.randint(1, 100)  # Secret number
            attempts_left = attempts_allowed
            total_attempts = 0

            # Inner loop → guessing attempts
            while attempts_left > 0:
                print(f"Attempts left: {attempts_left}")
                user_input = input("\nEnter your guess >>> ").strip()

                # Allow graceful exit mid-game
                if user_input.lower() in ("exit", "quit"):
                    print("Goodbye! 👋")
                    return

                # Validate input
                if not user_input.isdigit():
                    print("⚠️ Please enter a valid number (1-100)!")
                    continue

                user_guess = int(user_input)
                if not 1 <= user_guess <= 100:
                    print("⚠️ Number must be between 1 and 100!")
                    continue

                total_attempts += 1

                # Correct guess 🎯
                if user_guess == number:
                    print(congrats)
                    print(f"✅ You guessed the number in {total_attempts} attempts.")

                    prev_best = self.scores[difficulty_name]
                    if prev_best is None or total_attempts < prev_best:
                        # Update best score
                        self.scores[difficulty_name] = total_attempts
                        self.save_scores()
                        print(f"🌟 New record for {difficulty_name}!")
                    else:
                        print(f"Your best for {difficulty_name} is still {prev_best} attempts.")
                    break
                else:
                    # Wrong guess
                    attempts_left -= 1
                    print("❌ Wrong guess.")
                    if user_guess > number:
                        print("Too high! Try a lower number.")
                    else:
                        print("Too low! Try a higher number.")

            else:
                # Out of attempts
                print(f"💀 Out of attempts! The number was {number}.")
                prev_best = self.scores[difficulty_name]
                if prev_best is not None:
                    print(f"Your best score for {difficulty_name} is {prev_best} attempts.")

            # Replay option
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again not in ("y", "yes"):
                print("Returning to main menu...\n")
                return

    # ------------------------------------------------------------------
    # INTERACTIVE LOOP
    # ------------------------------------------------------------------  
    def run(self) -> None:
        """
        Main game loop. Waits for user commands and dispatches them to handlers.
        """
        self.show_start()

        while True:
            try:
                user_input = input("> ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nExiting the game. Bye! 👋")
                break

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit"):
                print("Goodbye! 👋")
                break

            # Command dispatching
            if user_input == "start":
                self.show_start()
            elif user_input == "help":
                self.show_help()
            elif user_input == "scores":
                self.show_scores()
            elif user_input.isdigit() and int(user_input) in [1, 2, 3]:
                self.handle_guessing(int(user_input))
            else:
                print("⚠️ Invalid command. Type 'help' to see options.")


# ----------------------------------------------------------------------
# ENTRY POINT
# ----------------------------------------------------------------------
if __name__ == "__main__":
    game = NumberGuessingGame()
    game.run()
