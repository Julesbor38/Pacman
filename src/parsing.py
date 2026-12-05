"""Configuration: read the JSON file (with # comments) into a Config.

Every value is checked. A missing file, invalid JSON, a missing key, a
wrong type, an out-of-range number or an unknown key gives a warning on
stderr and a safe default: loading the configuration never stops the
game.
"""

import json
import sys
from dataclasses import dataclass, field, fields
from pathlib import Path
from typing import Any


MIN_LEVELS = 10
DEFAULT_LEVEL = {"width": 21, "height": 15}

BOUNDS: dict[str, tuple[int, int]] = {
    "lives": (1, 10),
    "pacgum": (10, 100),
    "points_per_pacgum": (0, 10_000),
    "points_per_super_pacgum": (0, 10_000),
    "points_per_ghost": (0, 10_000),
    "seed": (1, 2**31 - 1),
    "level_max_time": (10, 600),
    "width": (15, 101),
    "height": (15, 101),
}


def default_levels() -> list[dict[str, int]]:
    """Return MIN_LEVELS levels of the default size.

    Each level is a new dict, so changing one does not change the
    others.

    Returns:
        A list of MIN_LEVELS {"width": ..., "height": ...} dicts.
    """
    return [dict(DEFAULT_LEVEL) for _ in range(MIN_LEVELS)]


@dataclass
class Config:
    """Game settings, with the defaults used when a value is missing or bad.

    Attributes:
        highscore_filename: File where the highscores are saved.
        lives: Lives at the start of a game.
        pacgum: Percentage of free cells that get a pac-gum.
        points_per_pacgum: Points for eating a pac-gum.
        points_per_super_pacgum: Points for eating a super pac-gum.
        points_per_ghost: Points for eating an edible ghost.
        seed: Seed of the first level's maze.
        level_max_time: Time limit of a level, in seconds.
        levels: Size of each level's maze, at least MIN_LEVELS of them.
    """

    highscore_filename: str = "highscore.json"
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90
    levels: list[dict[str, int]] = field(default_factory=default_levels)


def _warn(message: str) -> None:
    """Print a configuration warning on stderr, without stopping the game.

    Args:
        message: The text of the warning.
    """
    print(f"config warning: {message}", file=sys.stderr)


def _check_value(name: str, value: Any, default: Any) -> Any:
    """Return a checked value for one key, or a safe replacement.

    The value must have exactly the type of the default (so true is not
    accepted as an int), must not be an empty string, and numbers listed
    in BOUNDS are clamped to their range. Each replacement prints a
    warning.

    Args:
        name: Name of the key, used in warnings and to find its bounds.
        value: The value read from the JSON file.
        default: The default value of the key.

    Returns:
        The value if valid, the clamped value if out of range, otherwise
        the default.
    """
    if type(value) is not type(default):
        _warn(f"{name}: expected {type(default).__name__}, using {default}")
        return default
    if isinstance(value, str) and not value.strip():
        _warn(f"{name}: empty string, using {default}")
        return default
    if name in BOUNDS:
        low, high = BOUNDS[name]
        if not low <= value <= high:
            clamped = min(max(value, low), high)
            _warn(f"{name} out of range, clamped to {clamped}")
            return clamped
    return value


def _read_levels(raw: Any) -> list[dict[str, int]]:
    """Read the list of levels, checking the size of each one.

    Entries that are not objects are skipped. A missing width or height
    takes the default, with a warning. A single level is used for all
    MIN_LEVELS levels, without a warning (it is the intended way to give
    every level the same size). With 2 to MIN_LEVELS - 1 levels, the last
    one is repeated, so every level keeps a size from the file. With no
    valid level, the default levels are used.

    Args:
        raw: The value of "levels" in the JSON file.

    Returns:
        At least MIN_LEVELS {"width": ..., "height": ...} dicts.
    """
    if not isinstance(raw, list):
        _warn("levels: list expected, using default levels")
        return default_levels()
    levels: list[dict[str, int]] = []
    for index, entry in enumerate(raw, start=1):
        if not isinstance(entry, dict):
            _warn(f"level {index} ignored: object expected")
            continue
        for key in entry:
            if key not in DEFAULT_LEVEL:
                _warn(f"level {index}: unknown key '{key}' ignored")
        for key in DEFAULT_LEVEL:
            if key not in entry:
                _warn(f"level {index}: missing '{key}', using default")
        levels.append({
            key: _check_value(key, entry.get(key, DEFAULT_LEVEL[key]),
                              DEFAULT_LEVEL[key])
            for key in ("width", "height")
        })
    if len(levels) == 1:
        return [dict(levels[0]) for _ in range(MIN_LEVELS)]
    if not levels:
        _warn("no valid level found, using default levels")
        return default_levels()
    if len(levels) < MIN_LEVELS:
        _warn(f"{len(levels)} levels found, repeating the last one "
              f"up to {MIN_LEVELS}")
        levels += [dict(levels[-1]) for
                   _ in range(MIN_LEVELS - len(levels))]
    return levels


def strip_comments(text: str) -> str:
    """Blank out the comment lines of the configuration text.

    A comment is a line whose first non-space character is #. It is
    replaced by an empty line rather than removed, so the line numbers
    in JSON error messages still match the file.

    Args:
        text: Content of the configuration file.

    Returns:
        The same text, with comment lines empty.
    """
    return "\n".join("" if line.lstrip().startswith("#")
                     else line for line in text.splitlines())


def load_config(path: str) -> Config:
    """Load the configuration file, falling back to defaults on errors.

    A missing or unreadable file, invalid JSON or a root that is not an
    object gives the full default configuration. Otherwise each known
    key is checked with _check_value and the levels with _read_levels;
    a missing key takes its default and an unknown key is ignored, both
    with a warning. A file that is not valid UTF-8 is reported as
    unreadable, not as invalid JSON. This function never raises.

    Args:
        path: Path of the JSON configuration file.

    Returns:
        The configuration to use.
    """
    config = Config()
    file = Path(path)
    if not file.is_file():
        _warn(f"config file not found: {path}, using defaults")
        return config
    try:
        data = json.loads(strip_comments(file.read_text(encoding="utf-8")))
    except (OSError, UnicodeDecodeError) as error:
        _warn(f"cannot read {path}: {error}, using defaults")
        return config
    except (ValueError, RecursionError) as error:
        _warn(f"invalid JSON: {error}, using defaults")
        return config
    if not isinstance(data, dict):
        _warn("config root must be a JSON object, using defaults")
        return config
    known_keys = {item.name for item in fields(Config)}
    for key in data:
        if key not in known_keys:
            _warn(f"unknown key '{key}' ignored")
    for item in fields(Config):
        if item.name not in data:
            _warn(f"missing key '{item.name}', using default")
            continue
        if item.name == "levels":
            continue
        default = getattr(config, item.name)
        setattr(config, item.name, _check_value(
            item.name, data[item.name], default))
    if "levels" in data:
        config.levels = _read_levels(data["levels"])
    return config
