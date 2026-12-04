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
MAX_SCORE = 9_999_999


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

        A valid score is an int (not a bool) from 0 to MAX_SCORE, so it
        always fits in the score column of the highscore screen.

        Args:
            score: The value to check, for example read from the JSON file.

        Returns:
            True if the score is valid, otherwise False.
        """
        return type(score) is int and 0 <= score <= MAX_SCORE

    def __str__(self) -> str:
        """Return a string representation of the score."""
        return f"{self.name} {self.score}"


class Highscores:
    """Top scores table, kept in memory and saved to a JSON file.

    The file is never overwritten unless load() found it missing or
    found a JSON list in it. This protects any other file given as
    highscore_filename, such as the configuration file itself or a
    source file, from being replaced by the scores.

    Attributes:
        path: Path of the JSON file holding the highscores.
        scores: Valid scores, at most MAX_SCORES of them.
        can_save: True only once load() has checked that the file is
            missing or is a highscore file; save() writes nothing
            otherwise.
    """

    def __init__(self, filename: str) -> None:
        """Create an empty table linked to a file, without reading it.

        Saving is not allowed yet (can_save is False): call load() first,
        so the file is checked before anything is written to it.

        Args:
            filename: Name of the JSON file, from the configuration.
        """
        self.path = Path(filename)
        self.scores: list[Score] = []
        self.can_save: bool = False

    def load(self) -> None:
        """Read the scores from the file, keeping only the valid entries.

        A missing file is normal on the first launch and gives an empty
        table. An unreadable file, invalid JSON or a root that is not a
        list gives a warning and an empty table. Each invalid entry is
        skipped with a warning, and the other entries are kept. This
        method never raises.

        Also sets can_save: True for a missing file or a JSON list (a
        highscore file), False otherwise, so save() will not overwrite
        a file that is something else.
        """
        self.scores = []

        try:
            with self.path.open(encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            self.can_save = True
            return
        except (OSError, ValueError, RecursionError) as error:
            _warn(f"cannot read {self.path}: {error}, starting empty, "
                  f"the file will not be overwritten")
            self.can_save = False
            return
        if not isinstance(data, list):
            _warn(f"{self.path} is not a list, starting empty")
            self.can_save = False
            return
        self.can_save = True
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
        self._sort_and_trim()

    def _sort_and_trim(self) -> None:
        """Sort the scores from best to worst and keep the top MAX_SCORES.

        The sort is stable: on a tie, the older score stays first.
        """
        self.scores.sort(key=lambda entry: entry.score, reverse=True)
        del self.scores[MAX_SCORES:]

    def is_highscore(self, score: int) -> bool:
        """Check if a score is high enough to enter the table.

        While the table is not full, every score enters. Once it is full,
        the score must be strictly higher than the last one: on a tie,
        the older score keeps its place.

        Args:
            score: The score to check.

        Returns:
            True if the score would enter the table, otherwise False.
        """
        if len(self.scores) < MAX_SCORES:
            return True
        return score > self.scores[-1].score

    def add(self, name: str, score: int) -> bool:
        """Add a score to the table if it is valid and high enough.

        Spaces around the name are removed first. The table is then
        sorted again and cut to MAX_SCORES entries. The file is not
        written: call save() for that.

        Args:
            name: Player name, checked with Score.is_valid_name.
            score: Final score, checked with Score.is_valid_score.

        Returns:
            True if the score was added, False if it was invalid or too
            low to enter the table.
        """
        name = name.strip()
        if not Score.is_valid_name(name) or not Score.is_valid_score(score):
            return False
        if not self.is_highscore(score):
            return False
        self.scores.append(Score(name, score))
        self._sort_and_trim()
        return True

    def save(self) -> None:
        """Write the scores to the file, creating it if necessary.

        The file holds a JSON list of {"name": ..., "score": ...}
        objects, the format read by load(). Nothing is written when
        can_save is False (load() not called, or the file is not a
        highscore file): a warning is printed instead. If the file
        cannot be written, a warning is printed too. In every case the
        game goes on: this method never raises.
        """
        if not self.can_save:
            _warn(f"{self.path} is not a highscore file, scores not saved "
                  f"to avoid overwriting it")
            return
        data = [{"name": s.name, "score": s.score} for s in self.scores]
        try:
            with self.path.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except (OSError, ValueError) as error:
            _warn(f"cannot save {self.path}: {error}")
