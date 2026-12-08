"""Collision: where a character is, and whether two characters touch.

Positions are decimal, in cells: a character on cell (3, 5) moving right
with progress 0.4 is at (3.4, 5). Comparing these positions, and not only
the cells, catches two characters that cross each other in a corridor.
"""

import math

from .pellets import Cell
from .player import Direction

# Two characters touch when their centres are closer than this, in cells.
CATCH_DISTANCE = 0.5

Point = tuple[float, float]


def position_of(cell: Cell, direction: Direction | None,
                progress: float) -> Point:
    """Return the decimal position of a character, in cells.

    Args:
        cell: The (x, y) cell the character is on.
        direction: Where it moves, or None when it stands still.
        progress: Part of the way to the next cell, from 0 to 1.

    Returns:
        The (x, y) position, in cells, between the cell and the next one.
    """
    x, y = float(cell[0]), float(cell[1])
    if direction is None:
        return x, y
    dx, dy = direction.value
    return x + dx * progress, y + dy * progress


def distance_to_origin(start: Point, end: Point) -> float:
    """Return the closest distance from the origin to the segment start-end.

    The segment is the path the difference between two characters took
    during one frame. Checking the whole segment catches a crossing even
    when a frame is long enough for the two to pass each other.

    Args:
        start: The difference at the previous frame.
        end: The difference at this frame.

    Returns:
        The smallest distance, in cells, between the origin and the
        segment.
    """
    ax, ay = start
    bx, by = end
    vx, vy = bx - ax, by - ay
    length_squared = vx * vx + vy * vy
    if length_squared == 0:
        return math.hypot(ax, ay)
    t = -(ax * vx + ay * vy) / length_squared
    t = min(max(t, 0.0), 1.0)
    return math.hypot(ax + t * vx, ay + t * vy)
