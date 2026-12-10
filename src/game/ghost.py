"""Ghosts: logic only. Each ghost aims at a target cell with BFS."""
from enum import Enum
from abc import ABC, abstractmethod
from typing import ClassVar

from .pathfinding import (
    ahead,
    distance_squared,
    first_step,
    nearest_free,
)
from .collision import (
    CATCH_DISTANCE,
    Point,
    distance_to_origin,
    position_of,
)
from .pellets import Cell
from .player import Direction, can_move

GHOST_SPEED = 5.0
# Clyde chases Pac-Man only while he is farther than this many cells.
CLYDE_SHY_DISTANCE = 8
# When Pac-Man stays still, a ghost circles him: it aims at the four
# cells ORBIT_RADIUS away, one after the other, every ORBIT_STEP seconds.
ORBIT_RADIUS = 4
ORBIT_STEP = 1.0
ORBIT_OFFSETS = (
    (0, -ORBIT_RADIUS),
    (ORBIT_RADIUS, 0),
    (0, ORBIT_RADIUS),
    (-ORBIT_RADIUS, 0),
)


FRIGHTENED_TIME = 10.0

FRIGHTENED_SPEED_RATIO = 0.7

EATEN_TIME = 10.0


class GhostMode(Enum):
    """What a ghost is doing, which decides how it moves and is drawn.

    CHASE: it hunts Pac-Man and costs him a life on contact.
    FRIGHTENED: after a super pac-gum, it is blue, slower, flees to the
    corner farthest from Pac-Man and can be eaten.
    EATEN: it is hidden on its start cell until EATEN_TIME is over.
    """

    CHASE = "chase"
    FRIGHTENED = "frightened"
    EATEN = "eaten"


REVERSE = {
    Direction.UP: Direction.DOWN,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
}


class Ghost(ABC):
    """Base class of the four ghosts.

    A ghost moves like Pac-Man: from cell centre to cell centre, with a
    progress between 0 and 1. At each centre it takes the first move of
    a shortest path to its target cell, and it never turns back unless
    that is the only way on. A ghost never stops: when it is already on
    its target, it keeps moving to the open neighbour nearest the target.

    When Pac-Man stays still, a ghost that orbits (all but Blinky) circles
    him instead of going to target_cell().

    The game gives the ghost what it needs with aim() before each
    update. Each subclass defines its own target_cell().

    Attributes:
        kind: The ghost's name, such as "blinky"; it also names its
            sprite. Each subclass sets it.
        orbits_when_still: Whether the ghost circles Pac-Man when he
            stays still. Each subclass may change it.
        cell: The (x, y) cell the ghost is on.
        direction: The direction the ghost moves in, or None when it
            stands still.
        progress: Part of the way to the next cell already travelled,
            from 0 (centre of cell) to 1 (centre of the next cell).
        speed: Cells per second.
        pacman_cell: Where Pac-Man is, as last given by aim().
        pacman_facing: The direction Pac-Man last moved in.
        blinky_cell: Where Blinky is, as last given by aim().
        pacman_moving: Whether Pac-Man is moving, as last given by aim().
        still_time: Seconds since Pac-Man last moved.
    """

    kind: ClassVar[str]
    orbits_when_still: ClassVar[bool] = True

    def __init__(self, cell: Cell, speed: float = GHOST_SPEED) -> None:
        """Place the ghost on a cell, standing still.

        Args:
            cell: The (x, y) cell where the ghost starts.
            speed: Cells per second.
        """
        self.cell = cell
        self.home = cell
        self.mode = GhostMode.CHASE
        self.direction: Direction | None = None
        self.progress = 0.0
        self.speed = speed
        self.pacman_cell = cell
        self.pacman_facing = Direction.RIGHT
        self.blinky_cell = cell
        self.pacman_moving = True
        self.still_time = 0.0
        self.frightened_left = 0.0
        self.eaten_left = 0.0
        self._offset: Point | None = None

    def aim(self, pacman_cell: Cell, pacman_facing: Direction,
            blinky_cell: Cell, pacman_moving: bool) -> None:
        """Give the ghost what it needs to choose its target.

        Args:
            pacman_cell: The (x, y) cell Pac-Man is on.
            pacman_facing: The direction Pac-Man last moved in.
            blinky_cell: The (x, y) cell Blinky is on.
            pacman_moving: Whether Pac-Man is moving this frame.
        """
        self.pacman_cell = pacman_cell
        self.pacman_facing = pacman_facing
        self.blinky_cell = blinky_cell
        self.pacman_moving = pacman_moving

    def is_dangerous(self) -> bool:
        """Return True when the ghost can hurt Pac-Man."""
        return self.mode == GhostMode.CHASE

    def frighten(self, duration: float = FRIGHTENED_TIME) -> None:
        """Make the ghost frightened for duration seconds, unless eaten.

        Called by the game when Pac-Man eats a super pac-gum.

        Args:
            duration: How long the ghost stays frightened, in seconds.
        """
        if self.mode == GhostMode.EATEN:
            return
        self.mode = GhostMode.FRIGHTENED
        self.frightened_left = duration

    def eaten(self) -> None:
        """Hide the ghost on its start cell after Pac-Man ate it.

        It stays hidden and still for EATEN_TIME seconds; then the game
        calls revive().
        """
        self.mode = GhostMode.EATEN
        self.eaten_left = EATEN_TIME
        self.cell = self.home
        self.direction = None
        self.progress = 0.0
        self._offset = None

    def is_ready(self) -> bool:
        """Return True when a hidden ghost is due to come back.

        Returns:
            True while the ghost is eaten and its hiding time is over.
        """
        return self.mode == GhostMode.EATEN and self.eaten_left <= 0

    def revive(self, frightened_left: float) -> None:
        """Bring a hidden ghost back on its start cell.

        If the level's frightened mode is still running, the ghost comes
        back frightened for the time left; otherwise it chases again.

        Args:
            frightened_left: Seconds of frightened mode still running,
                0 when it is over.
        """
        if frightened_left > 0:
            self.mode = GhostMode.FRIGHTENED
            self.frightened_left = frightened_left
        else:
            self.mode = GhostMode.CHASE

    def is_visible(self) -> bool:
        """Return True when the ghost should be drawn.

        Returns:
            False while the ghost is eaten and hidden, True otherwise.
        """
        return self.mode != GhostMode.EATEN

    def current_speed(self) -> float:
        """Return the speed for the current mode, in cells per second.

        Returns:
            The normal speed, slower when frightened.
        """
        if self.mode == GhostMode.FRIGHTENED:
            return self.speed * FRIGHTENED_SPEED_RATIO
        return self.speed

    def flee_cell(self, maze: list[list[int]]) -> Cell:
        """Return the corner farthest from Pac-Man, to flee to.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            The free corner cell farthest from Pac-Man.
        """
        return max(corner_spawn_cells(maze),
                   key=lambda corner: distance_squared(corner,
                                                       self.pacman_cell))

    def touches(self, pacman_cell: Cell,
                pacman_direction: Direction | None,
                pacman_progress: float) -> bool:
        """Return True when this ghost met Pac-Man since the last call.

        Call it once per frame. It looks at the whole path the offset
        between the two characters took since the previous call, so a
        crossing is seen even when a frame is long. The first call only
        measures the distance now.

        Args:
            pacman_cell: The (x, y) cell Pac-Man is on.
            pacman_direction: Where Pac-Man moves, or None.
            pacman_progress: Pac-Man's progress to the next cell, 0 to 1.

        Returns:
            True when the two characters came within CATCH_DISTANCE.
        """
        ghost_x, ghost_y = position_of(self.cell, self.direction,
                                       self.progress)
        pac_x, pac_y = position_of(pacman_cell, pacman_direction,
                                   pacman_progress)
        offset = (ghost_x - pac_x, ghost_y - pac_y)
        previous = self._offset if self._offset is not None else offset
        self._offset = offset
        return distance_to_origin(previous, offset) <= CATCH_DISTANCE

    @abstractmethod
    def target_cell(self, maze: list[list[int]]) -> Cell:
        """Return the cell this ghost tries to reach.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            A free (x, y) cell of the maze.
        """

    def orbit_cell(self, maze: list[list[int]]) -> Cell:
        """Return the next cell of the circle around Pac-Man.

        The four cells ORBIT_RADIUS away are visited in turn, one every
        ORBIT_STEP seconds. Each ghost starts at a different point of the
        circle, so they do not all go to the same cell.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            A free (x, y) cell of the maze, on the circle.
        """
        index = int(self.still_time / ORBIT_STEP)
        index += GHOST_KINDS.index(self.kind)
        dx, dy = ORBIT_OFFSETS[index % len(ORBIT_OFFSETS)]
        px, py = self.pacman_cell
        return nearest_free(maze, (px + dx, py + dy))

    def current_target(self, maze: list[list[int]]) -> Cell:
        """Return the cell to aim at this frame.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            The orbit cell when Pac-Man is still and the ghost orbits,
            otherwise the cell given by target_cell().
        """
        if self.mode == GhostMode.FRIGHTENED:
            return self.flee_cell(maze)
        if self.pacman_moving or not self.orbits_when_still:
            return self.target_cell(maze)
        return self.orbit_cell(maze)

    def update(self, dt: float, maze: list[list[int]]) -> None:
        """Move the ghost for the time elapsed since the last frame.

        This is the same loop as Pac-Man's: progress grows with the
        speed, each whole cell is one step, and a wall stops the ghost
        with its progress back at 0.

        Args:
            dt: Time elapsed since the last frame, in seconds.
            maze: Wall codes of the maze, indexed maze[y][x].
        """
        if self.pacman_moving:
            self.still_time = 0.0
        else:
            self.still_time += dt
        if self.mode == GhostMode.EATEN:
            self.eaten_left -= dt
            return
        if self.mode == GhostMode.FRIGHTENED:
            self.frightened_left -= dt
            if self.frightened_left <= 0:
                self.mode = GhostMode.CHASE
        if self.direction is None:
            self.choose_direction(maze)
            if self.direction is None:
                self.progress = 0.0
                return
        self.progress += self.current_speed() * dt
        while self.progress >= 1:
            self.progress -= 1
            self.step(maze)
            if self.direction is None:
                self.progress = 0.0
                return

    def step(self, maze: list[list[int]]) -> None:
        """Arrive at the next cell, then choose the next direction.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].
        """
        if self.direction is not None:
            dx, dy = self.direction.value
            self.cell = (self.cell[0] + dx, self.cell[1] + dy)
        self.choose_direction(maze)

    def choose_direction(self, maze: list[list[int]]) -> None:
        """Take the first move of a shortest path to the target cell.

        The reverse direction is avoided first. If that leaves no path,
        the ghost is in a dead end and may turn back. If the ghost is
        already on its target, it keeps moving (see keep_moving).

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].
        """
        target = self.current_target(maze)
        reverse = REVERSE[self.direction] if self.direction else None
        step = first_step(maze, self.cell, target, reverse)
        if step is None and reverse is not None:
            step = first_step(maze, self.cell, target, None)
        if step is None:
            step = self.keep_moving(maze, target, reverse)
        self.direction = step

    def keep_moving(self, maze: list[list[int]], target: Cell,
                    reverse: Direction | None) -> Direction | None:
        """Take the open neighbour nearest the target, so the ghost moves on.

        Used when the ghost is already on its target, where no path leads
        anywhere. Reverse is avoided unless it is the only open way.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].
            target: The (x, y) cell the ghost is aiming at.
            reverse: The direction the ghost must not take, or None.

        Returns:
            The direction of the chosen neighbour, or None when the ghost
            is walled in on every side.
        """
        options = [d for d in Direction if can_move(maze, self.cell, d)]
        forward = [d for d in options if d != reverse]
        if forward:
            options = forward
        if not options:
            return None
        return min(options, key=lambda d: distance_squared(
            (self.cell[0] + d.value[0], self.cell[1] + d.value[1]),
            target,
        ))


class Blinky(Ghost):
    """Red ghost: goes straight for Pac-Man, even when he stays still."""

    kind = "blinky"
    orbits_when_still = False

    def target_cell(self, maze: list[list[int]]) -> Cell:
        """Return Pac-Man's current cell.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            Pac-Man's (x, y) cell.
        """
        return self.pacman_cell


class Pinky(Ghost):
    """Pink ghost: aims four cells in front of Pac-Man."""

    kind = "pinky"

    def target_cell(self, maze: list[list[int]]) -> Cell:
        """Return the free cell four cells ahead of Pac-Man.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            The (x, y) cell in front of Pac-Man, inside the maze.
        """
        return ahead(self.pacman_cell, self.pacman_facing, 4, maze)


class Inky(Ghost):
    """Blue ghost: pincers Pac-Man, using Blinky's position."""

    kind = "inky"

    def target_cell(self, maze: list[list[int]]) -> Cell:
        """Return the mirror of Blinky through the cell two ahead of Pac-Man.

        The pivot is two cells in front of Pac-Man. Doubling the pivot
        and removing Blinky's cell gives the point on the other side of
        the pivot, so Inky closes in on Pac-Man from the opposite side.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            A free (x, y) cell of the maze.
        """
        px, py = ahead(self.pacman_cell, self.pacman_facing, 2, maze)
        bx, by = self.blinky_cell
        return nearest_free(maze, (2 * px - bx, 2 * py - by))


class Clyde(Ghost):
    """Orange ghost: chases Pac-Man from afar, retreats when close."""

    kind = "clyde"

    def target_cell(self, maze: list[list[int]]) -> Cell:
        """Return Pac-Man's cell when far, the bottom-left corner when near.

        Args:
            maze: Wall codes of the maze, indexed maze[y][x].

        Returns:
            Pac-Man's (x, y) cell, or the free cell nearest the bottom-left
            corner of the maze.
        """
        far = distance_squared(self.cell, self.pacman_cell)
        if far > CLYDE_SHY_DISTANCE * CLYDE_SHY_DISTANCE:
            return self.pacman_cell
        return nearest_free(maze, (0, len(maze) - 1))


GHOST_CLASSES: tuple[type[Ghost], ...] = (Blinky, Pinky, Inky, Clyde)
GHOST_KINDS = tuple(ghost.kind for ghost in GHOST_CLASSES)


def corner_spawn_cells(maze: list[list[int]]) -> list[Cell]:
    """Return one start cell per ghost, each in a different corner.

    Blinky starts top-left, Pinky top-right, Inky bottom-left and Clyde
    bottom-right, in the order of GHOST_CLASSES. A corner that is the
    42 pillar gives the nearest free cell instead.

    Args:
        maze: Wall codes of the maze, indexed maze[y][x].

    Returns:
        The start cell of each ghost, in the order of GHOST_CLASSES.
    """
    width = len(maze[0])
    height = len(maze)
    corners = [
        (0, 0),
        (width - 1, 0),
        (0, height - 1),
        (width - 1, height - 1),
    ]
    return [nearest_free(maze, corner) for corner in corners]
