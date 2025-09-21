"""
Automated tests for the Number Guessing Game project.

Uses pytest and unittest.mock to simulate user input/output and test:
- File handling (load_scores, save_scores)
- Command handling (start/help/scores/exit/invalid)
- Guessing logic (correct guess, wrong guess, out of attempts, replay)
- Exit handling via quit/exit/KeyboardInterrupt
"""

import os
import json
import tempfile
import pytest
from unittest.mock import patch, mock_open
from number_guessing.cli import NumberGuessingGame


# ----------------------------------------------------------------------
# FIXTURES
# ----------------------------------------------------------------------
@pytest.fixture
def temp_scores_file():
    """Create a temporary scores.json file for isolated tests."""
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        filename = tmp.name
    yield filename
    if os.path.exists(filename):
        os.remove(filename)


@pytest.fixture
def game(temp_scores_file):
    """Return a fresh game instance with a temporary scores file."""
    return NumberGuessingGame(filename=temp_scores_file)


# ----------------------------------------------------------------------
# FILE HANDLING TESTS
# ----------------------------------------------------------------------
def test_load_scores_creates_file_if_missing(temp_scores_file):
    if os.path.exists(temp_scores_file):
        os.remove(temp_scores_file)
    game = NumberGuessingGame(filename=temp_scores_file)
    assert os.path.exists(temp_scores_file)
    assert set(game.scores.keys()) == {"Easy", "Medium", "Hard"}


def test_load_scores_resets_on_corrupted_file(temp_scores_file):
    with open(temp_scores_file, "w", encoding="utf-8") as f:
        f.write("not json!")
    game = NumberGuessingGame(filename=temp_scores_file)
    assert all(v is None for v in game.scores.values())


def test_save_scores_writes_to_file(game):
    game.scores["Easy"] = 5
    game.save_scores()
    with open(game.filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data["Easy"] == 5


# ----------------------------------------------------------------------
# COMMAND TESTS
# ----------------------------------------------------------------------
def test_show_start_prints_intro(game, capsys):
    game.show_start()
    output = capsys.readouterr().out
    assert "Welcome to the Number Guessing Game" in output
    assert "Easy (10 chances)" in output


def test_show_help_prints_commands(game, capsys):
    game.show_help()
    output = capsys.readouterr().out
    assert "Available commands" in output
    assert "scores" in output
    assert "exit" in output


def test_show_scores_prints_no_scores(game, capsys):
    game.show_scores()
    output = capsys.readouterr().out
    assert "No score yet" in output


def test_run_quit_command(game, capsys):
    with patch("builtins.input", side_effect=["quit"]):
        game.run()
    output = capsys.readouterr().out
    assert "Goodbye" in output


def test_run_invalid_command(game, capsys):
    with patch("builtins.input", side_effect=["foobar", "quit"]):
        game.run()
    output = capsys.readouterr().out
    assert "Invalid command" in output


def test_run_keyboard_interrupt(game, capsys):
    with patch("builtins.input", side_effect=KeyboardInterrupt):
        game.run()
    output = capsys.readouterr().out
    assert "Exiting the game" in output


# ----------------------------------------------------------------------
# GUESSING LOGIC TESTS
# ----------------------------------------------------------------------
def test_handle_guessing_correct_first_try(game, capsys):
    with patch("random.randint", return_value=50):
        with patch("builtins.input", side_effect=["50", "n"]):
            game.handle_guessing(1)  # Easy mode
    output = capsys.readouterr().out
    assert "Well done" in output or "✅" in output
    assert "New record" in output


def test_handle_guessing_wrong_then_correct(game, capsys):
    with patch("random.randint", return_value=30):
        with patch("builtins.input", side_effect=["10", "30", "n"]):
            game.handle_guessing(2)  # Medium mode
    output = capsys.readouterr().out
    assert "Too low" in output
    assert "Great job" in output


def test_handle_guessing_out_of_attempts(game, capsys):
    with patch("random.randint", return_value=90):
        # Hard mode, only 3 attempts
        with patch("builtins.input", side_effect=["10", "20", "30", "n"]):
            game.handle_guessing(3)
    output = capsys.readouterr().out
    assert "Out of attempts" in output
    assert "The number was 90" in output


def test_handle_guessing_exit_mid_game(game, capsys):
    with patch("random.randint", return_value=42):
        with patch("builtins.input", side_effect=["quit"]):
            game.handle_guessing(1)
    output = capsys.readouterr().out
    assert "Goodbye" in output


def test_handle_guessing_replay(game, capsys):
    # First game: correct guess, replay = yes
    # Second game: quit mid-game
    with patch("random.randint", side_effect=[25, 60]):
        with patch("builtins.input", side_effect=["25", "y", "quit"]):
            game.handle_guessing(1)
    output = capsys.readouterr().out
    assert "Goodbye! 👋" in output
    # Optionally also check first game success message
    assert "Well done" in output
