"""Highscores: load, check, add and save the top 10 scores.

The scores are stored as a JSON list of {"name": ..., "score": ...}
objects. This module does not use pygame, so it can be tested alone.
"""

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TypeGuard


MAX_SCORES = 10
MAX_NAME_LENGTH = 10


def _warn(message: str) -> None:
    """Print a highscore warning on stderr, without stopping the game.

    Args:
        message: The text of the warning.
    """
    print(f"highscore warning: {message}", file=sys.stderr)


@dataclass
class Score:
    """One line of the highscore table.

    Attributes:
        name: Player name, 1 to 10 ASCII letters, digits or spaces.
        score: Final score of the game, a non-negative integer.
    """

    name: str
    score: int

    @staticmethod
    def is_valid_name(name: object) -> TypeGuard[str]:
        """Check that a value can be used as a player name.

        A valid name is a string of at most MAX_NAME_LENGTH characters,
        made only of ASCII letters, digits and spaces, and not only
        spaces.

        Args:
            name: The value to check, for example read from the JSON file.

        Returns:
            True if the name is valid, otherwise False.
        """
        if not isinstance(name, str):
            return False
        if not name.strip() or len(name) > MAX_NAME_LENGTH:
            return False
        return all((c.isascii() and c.isalnum()) or c == " " for c in name)

    @staticmethod
    def is_valid_score(score: object) -> TypeGuard[int]:
        """Check that a value can be used as a score.

        A valid score is an int (not a bool) greater than or equal to 0.

        Args:
            score: The value to check, for example read from the JSON file.

        Returns:
            True if the score is valid, otherwise False.
        """
        return type(score) is int and score >= 0

    def __str__(self) -> str:
        """Return a string representation of the score."""
        return f"{self.name} {self.score}"


class Highscores:
    """Top scores table, kept in memory and saved to a JSON file.

    Attributes:
        path: Path of the JSON file holding the highscores.
        scores: Valid scores, at most MAX_SCORES of them.
    """

    def __init__(self, filename: str) -> None:
        """Create an empty table linked to a file, without reading it.

        Args:
            filename: Name of the JSON file, from the configuration.
        """
        self.path = Path(filename)
        self.scores: list[Score] = []

    def load(self) -> None:
        """Read the scores from the file, keeping only the valid entries.

        A missing file is normal on the first launch and gives an empty
        table. An unreadable file, invalid JSON or a root that is not a
        list gives a warning and an empty table. Each invalid entry is
        skipped with a warning, and the other entries are kept. This
        method never raises.
        """
        self.scores = []

        try:
            with self.path.open(encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
            _warn(f"cannot read {self.path}: {error}, starting empty")
            return
        if not isinstance(data, list):
            _warn(f"{self.path} is not a list, starting empty")
            return
        for entry in data:
            if not isinstance(entry, dict):
                _warn(f"invalid entry ignored: {entry}")
                continue
            name = entry.get("name")
            score = entry.get("score")
            if Score.is_valid_name(name) and Score.is_valid_score(score):
                self.scores.append(Score(name, score))
            else:
                _warn(f"invalid entry ignored: {entry}")
