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
    """Pac-Man's position and current direction in the maze.

    Attributes:
        cell: The (x, y) cell the player is on.
        direction: The direction the player moves in, or None when the
            player stands still.
    """

    cell: Cell
    direction: Direction | None = None
