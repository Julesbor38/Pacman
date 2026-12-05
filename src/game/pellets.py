"""Pac-gums and super pac-gums: where they are and what eating them gives."""

import random
from dataclasses import dataclass, field

from ..maze import PILLAR_42

Cell = tuple[int, int]


@dataclass
class Pellets:
    """Cells that still hold a pac-gum or a super pac-gum."""

    dots: set[Cell] = field(default_factory=set)
    super_dots: set[Cell] = field(default_factory=set)

    def eat(self, cell: Cell) -> str | None:
        """Remove the pellet on this cell and return its kind, if any.

        Args:
            cell: The (x, y) cell Pac-Man is on.

        Returns:
            "pacgum" or "super" for the pellet eaten, or None if the
            cell was empty.
        """
        if cell in self.dots:
            self.dots.remove(cell)
            return "pacgum"
        if cell in self.super_dots:
            self.super_dots.remove(cell)
            return "super"
        return None

    def is_empty(self) -> bool:
        """Return True when every pellet has been eaten."""
        return not self.dots and not self.super_dots


def create_pellets(
    maze: list[list[int]], percent: int, seed: int, start: Cell | None = None
) -> Pellets:
    """Cover a percentage of free cells with pac-gums, and add corner pellets.

    The four corners get a super pac-gum each and are left out of the
    percentage. The same seed always gives the same placement. Cells of
    the 42 pillar and the start cell never get a pellet.

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].
        percent: Percentage of free cells to cover, from the config.
        seed: Seed of the random placement.
        start: Pac-Man's start cell, kept empty, or None.

    Returns:
        The pac-gums and super pac-gums of the level.
    """
    height = len(maze)
    width = len(maze[0])
    corners = [
        (0, 0),
        (width - 1, 0),
        (0, height - 1),
        (width - 1, height - 1),
    ]
    free = [
        (x, y)
        for y in range(height)
        for x in range(width)
        if maze[y][x] != PILLAR_42
        and (x, y) != start
        and (x, y) not in corners
    ]
    count = round(len(free) * percent / 100)
    rng = random.Random(seed)
    pellets = Pellets(dots=set(rng.sample(free, count)))
    for x, y in corners:
        if maze[y][x] != PILLAR_42 and (x, y) != start:
            pellets.super_dots.add((x, y))
    return pellets
