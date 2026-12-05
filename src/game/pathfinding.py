"""Pathfinding: the next move of a ghost, and the cells it aims at."""

from collections import deque

from ..maze import PILLAR_42
from .pellets import Cell
from .player import Direction, can_move


def distance_squared(cell: Cell, target: Cell) -> int:
    """Return the squared straight-line distance between two cells.

    Squared, so no square root is needed to compare two distances.

    Args:
        cell: The (x, y) cell to measure from.
        target: The (x, y) cell to measure to.

    Returns:
        The sum of the squared differences in x and y.
    """
    dx = cell[0] - target[0]
    dy = cell[1] - target[1]
    return dx * dx + dy * dy


def nearest_free(maze: list[list[int]], cell: Cell) -> Cell:
    """Return a free cell of the maze, as close as possible to cell.

    The cell is first brought back inside the grid, so a target computed
    beyond the edge still gives a real cell. If that cell is the 42
    pillar, the closest free cell is used instead.

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].
        cell: The (x, y) cell wanted, possibly outside the maze.

    Returns:
        The (x, y) cell that is inside the maze and is not the pillar.
    """
    width = len(maze[0])
    height = len(maze)
    x = min(max(cell[0], 0), width - 1)
    y = min(max(cell[1], 0), height - 1)
    if maze[y][x] != PILLAR_42:
        return (x, y)
    free = [
        (i, j)
        for j in range(height)
        for i in range(width)
        if maze[j][i] != PILLAR_42
    ]
    return min(free, key=lambda c: distance_squared(c, (x, y)))


def ahead(cell: Cell, direction: Direction, steps: int,
          maze: list[list[int]]) -> Cell:
    """Return the free cell that lies `steps` cells in front of a cell.

    Args:
        cell: The (x, y) cell to look ahead from.
        direction: The direction the entity is facing.
        steps: How many cells ahead.
        maze: Wall codes of the maze, indexed maze[y][x].

    Returns:
        The (x, y) cell found by nearest_free.
    """
    dx, dy = direction.value
    return nearest_free(maze, (cell[0] + dx * steps, cell[1] + dy * steps))


def first_step(maze: list[list[int]], start: Cell, goal: Cell,
               reverse: Direction | None) -> Direction | None:
    """Return the first move of a shortest path from start to goal.

    A breadth-first search (BFS) explores the maze one ring of cells at
    a time, so the first time it reaches goal, the path is a shortest
    one. Each cell remembers the first move that leads to it, so the
    whole path never has to be rebuilt.

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].
        start: The (x, y) cell the search starts from.
        goal: The (x, y) cell to reach.
        reverse: A direction that must not be taken first, or None.

    Returns:
        The direction of the first move, or None when start is goal or
        no path exists.
    """
    if start == goal:
        return None
    first_move: dict[Cell, Direction] = {}
    seen = {start}
    queue: deque[Cell] = deque([start])
    while queue:
        cell = queue.popleft()
        for direction in Direction:
            if cell == start and direction == reverse:
                continue
            if not can_move(maze, cell, direction):
                continue
            dx, dy = direction.value
            nxt = (cell[0] + dx, cell[1] + dy)
            if nxt in seen:
                continue
            seen.add(nxt)
            move = direction if cell == start else first_move[cell]
            if nxt == goal:
                return move
            first_move[nxt] = move
            queue.append(nxt)
    return None
