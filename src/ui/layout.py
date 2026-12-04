"""Where the maze goes on the window: cell size and offsets."""

from dataclasses import dataclass


@dataclass
class MazeLayout:
    """Size and position of the maze on the window, in pixels.

    Attributes:
        cell: Side of one square cell.
        left: x of the left edge of the maze.
        top: y of the top edge of the maze.
    """

    cell: int
    left: int
    top: int


def maze_layout(columns: int,
                rows: int,
                width: int,
                height: int,
                hud_height: int,
                margin: int) -> MazeLayout:
    """Fit a maze in the window, as big as possible and centered.

    The cell is the largest whole number of pixels that lets the maze
    fit both in width and in height, inside the margins and below the
    HUD. The maze is then centered in the space left. Any maze size
    accepted by the configuration fits, down to one pixel per cell.

    Args:
        columns: Number of cells in a row of the maze.
        rows: Number of rows of the maze.
        width: Width of the window, in pixels.
        height: Height of the window, in pixels.
        hud_height: Height kept free at the top for the HUD, in pixels.
        margin: Smallest space kept around the maze, in pixels.

    Returns:
        The cell size and the position of the maze's top-left corner.
    """
    free_width = width - 2 * margin
    free_height = height - hud_height - 2 * margin
    cell = max(1, min(free_width // columns, free_height // rows))
    left = (width - columns * cell) // 2
    top = hud_height + (height - hud_height - rows * cell) // 2
    return MazeLayout(cell, left, top)
