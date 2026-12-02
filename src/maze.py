"""Level generation: wraps the assigned mazegenerator package."""

from mazegenerator import MazeGenerator

WALL_NORTH = 1
WALL_EAST = 2
WALL_SOUTH = 4
WALL_WEST = 8
PILLAR_42 = 15


def make_maze(width: int, height: int, seed: int) -> list[list[int]]:
    """Generate a braided maze; cells are indexed as maze[y][x]."""
    generator = MazeGenerator(size=(width, height), perfect=False, seed=seed)
    return generator.maze