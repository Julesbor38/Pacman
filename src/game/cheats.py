"""Test cheats: switches that make the game easier to check. Off by default."""

from dataclasses import dataclass


@dataclass
class Cheats:
    """Which test cheats are on.

    Attributes:
        invincible: Touching a chasing ghost costs no life.
        ghosts_frozen: Ghosts stay where they are and keep their mode.
        timer_frozen: The level timer does not go down.
    """

    invincible: bool = False
    ghosts_frozen: bool = False
    timer_frozen: bool = False
    fast_pacman: bool = False


FAST_FACTOR = 2.0
