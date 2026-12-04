"""Player: position, direction and moves through the maze."""

from dataclasses import dataclass
from enum import Enum

from ..maze import PILLAR_42, WALL_EAST, WALL_NORTH, WALL_SOUTH, WALL_WEST
from .pellets import Cell


class Direction(Enum):
    """The four moves, as (dx, dy) steps in cells.

    y grows downwards, as on the screen, so UP is (0, -1).
    """

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


# Wall bit to check in a cell before leaving it in each direction.
WALL_OF = {
    Direction.UP: WALL_NORTH,
    Direction.DOWN: WALL_SOUTH,
    Direction.LEFT: WALL_WEST,
    Direction.RIGHT: WALL_EAST,
}

PLAYER_SPEED = 6.0


def can_move(maze: list[list[int]], cell: Cell, direction: Direction) -> bool:
    """Check if the player can leave a cell in a direction.

    The move is blocked by a wall on that side of the cell, or by the
    edge of the grid (checked too, so the maze is never read outside
    its bounds).

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].
        cell: The (x, y) cell the player is on.
        direction: The direction to move in.

    Returns:
        True if the neighbour cell in that direction can be entered.
    """
    x, y = cell
    if maze[y][x] & WALL_OF[direction]:
        return False
    dx, dy = direction.value
    nx, ny = x + dx, y + dy
    return 0 <= nx < len(maze[0]) and 0 <= ny < len(maze)


def start_cell(maze: list[list[int]]) -> Cell:
    """Return the free cell closest to the middle of the maze.

    The subject puts the player in the middle of the maze, but the
    middle is often part of the 42 pillar, which cannot be entered.
    The distance is counted in cells (horizontal plus vertical gap).

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].

    Returns:
        The (x, y) cell where the player starts and respawns.
    """
    middle_x = len(maze[0]) // 2
    middle_y = len(maze) // 2
    free = [
        (x, y)
        for y in range(len(maze))
        for x in range(len(maze[0]))
        if maze[y][x] != PILLAR_42
    ]
    return min(free, key=lambda c: abs(c[0] - middle_x) + abs(c[1] - middle_y))


@dataclass
class Player:
    """Pac-Man's position, direction and speed in the maze.

    The player moves one whole cell at a time. The time spent is added
    up in progress, and each full cell of progress is one step.

    Attributes:
        cell: The (x, y) cell the player is on.
        direction: The direction the player moves in, or None when the
            player stands still.
        wanted: The last direction asked with the keyboard, or None. It
            is kept until it can be taken, so a turn asked before a
            crossing is done when the crossing is reached.
        progress: Part of the next cell already travelled, from 0 to 1.
        speed: Cells per second. Each player has its own, so the level
            or the cheat mode can change it.
    """

    cell: Cell
    direction: Direction | None = None
    wanted: Direction | None = None
    progress: float = 0.0
    speed: float = PLAYER_SPEED

    def update(self, dt: float, maze: list[list[int]]) -> None:
        """Move the player for the time elapsed since the last frame.

        One step is taken each time progress reaches a whole cell. The
        rest is kept, so the speed stays exact over time. A while loop
        is used so that a slow frame can take more than one step.

        Args:
            dt: Time elapsed since the last frame, in seconds.
            maze: Wall codes of the maze, indexed maze[y][x].
        """
        self.progress += self.speed * dt
        while self.progress >= 1:
            self.progress -= 1
            self.step(maze)

    def step(self, maze: list[list[int]]) -> None:
        """Move the player by one cell, if a wall does not block him.

        The wanted direction is taken if it is open; otherwise the
        player goes on straight. In front of a wall he stops (direction
        becomes None), but wanted is kept for later.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].
        """
        if self.wanted is not None and can_move(maze, self.cell, self.wanted):
            self.direction = self.wanted
        if self.direction is None:
            return
        if not can_move(maze, self.cell, self.direction):
            self.direction = None
            return
        dx, dy = self.direction.value
        self.cell = (self.cell[0] + dx, self.cell[1] + dy)
