"""Level generation: wraps the assigned mazegenerator package."""

from typing import TypeGuard

from mazegenerator import MazeGenerator

WALL_NORTH = 1
WALL_EAST = 2
WALL_SOUTH = 4
WALL_WEST = 8
PILLAR_42 = 15


class MazeError(Exception):
    """Raised when the maze generator fails or returns an unusable maze."""


def _is_valid_maze(maze: object, width: int,
                   height: int) -> TypeGuard[list[list[int]]]:
    """Check that the generator gave a height x width grid of wall codes.

    Args:
        maze: The value returned by the generator.
        width: Expected number of columns.
        height: Expected number of rows.

    Returns:
        True if maze is a list of height rows, each a list of width
        integers between 0 and 15, otherwise False.
    """
    if not isinstance(maze, list) or len(maze) != height:
        return False
    for row in maze:
        if not isinstance(row, list) or len(row) != width:
            return False
        for value in row:
            if type(value) is not int or not 0 <= value <= PILLAR_42:
                return False
    return True


def make_maze(width: int, height: int, seed: int) -> list[list[int]]:
    """Generate a braided maze; cells are indexed as maze[y][x].

    The package is used as-is, with perfect=False so the corridors
    have loops, as the subject asks.

    Args:
        width: Number of columns.
        height: Number of rows.
        seed: Seed for the generator; the same seed gives the same maze.

    Returns:
        The maze, one wall code per cell (bits WALL_NORTH, WALL_EAST,
        WALL_SOUTH, WALL_WEST, or PILLAR_42 for the "42" cells).

    Raises:
        MazeError: If the generator raises or returns an unusable maze.
    """
    try:
        maze = MazeGenerator(size=(width, height), perfect=False,
                             seed=seed).maze
    except Exception as error:
        raise MazeError(f"maze generator failed: {error}") from error
    if not _is_valid_maze(maze, width, height):
        raise MazeError(f"maze generator returned an unusable "
                        f"{width}x{height} maze")
    return maze
