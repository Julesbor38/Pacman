"""Game screen: the first level, with Pac-Man, pac-gums and score."""

from pathlib import Path

import pygame

from ...game.pellets import Pellets, create_pellets
from ...game.player import Direction, Player, start_cell
from ...maze import (
    PILLAR_42,
    WALL_EAST,
    WALL_NORTH,
    WALL_SOUTH,
    WALL_WEST,
    make_maze,
)
from ...parsing import Config
from ..canvas import Color, draw_circle, draw_line, put_pixel
from ..decor import resize_image
from ..font import draw_text, text_width
from ..layout import maze_layout
from ..state import State
from .base import Screen


MARGIN = 4
HUD_HEIGHT = 40
TEXT_SCALE = 3
WALL_COLOR: Color = (33, 33, 255)
PILLAR_COLOR: Color = (60, 60, 60)
TEXT_COLOR: Color = (255, 255, 255)
PACGUM_COLOR: Color = (255, 184, 151)
SUPER_PACGUM_COLOR: Color = (255, 255, 255)
ASSETS = Path(__file__).parent.parent / "assets"
# Arrows and WASD. event.key is the physical key, so ZQSD works too on an
# AZERTY keyboard.
KEY_DIRECTIONS = {
    pygame.K_UP: Direction.UP,
    pygame.K_w: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_s: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_a: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
    pygame.K_d: Direction.RIGHT,
}
# Pac-Man frames: 1.png mouth open, 2.png half open, 3.png closed. The
# cycle plays them back and forth, MOUTH_SPEED frames per second.
MOUTH_CYCLE = (0, 1, 2, 1)
MOUTH_SPEED = 12


def draw_cell(
    surface: pygame.Surface,
    value: int,
    left: int,
    top: int,
    cell: int
) -> None:
    """Draw the walls (or the 42 pillar) of one cell.

    The east and south walls are drawn at left + cell and top + cell,
    so two neighbour cells share the same wall line.

    Args:
        surface: The surface to draw on.
        value: Wall code of the cell (WALL_* bits, or PILLAR_42).
        left: x of the cell's left edge on the surface.
        top: y of the cell's top edge on the surface.
        cell: Side of the cell, in pixels.
    """
    right = left + cell
    bottom = top + cell
    if value == PILLAR_42:
        for py in range(top, bottom):
            for px in range(left, right):
                put_pixel(surface, px, py, PILLAR_COLOR)
        return
    if value & WALL_NORTH:
        draw_line(surface, left, top, right, top, WALL_COLOR)
    if value & WALL_EAST:
        draw_line(surface, right, top, right, bottom, WALL_COLOR)
    if value & WALL_SOUTH:
        draw_line(surface, left, bottom, right, bottom, WALL_COLOR)
    if value & WALL_WEST:
        draw_line(surface, left, top, left, bottom, WALL_COLOR)


def load_pacman_sprites(cell: int) -> dict[Direction, list[pygame.Surface]]:
    """Load the three Pac-Man frames of each direction, fitted to a cell.

    The frames are read from assets/pacman-<direction>/1.png to 3.png
    and resized once here, because resize_image is slow.

    Args:
        cell: Side of a maze cell, in pixels.

    Returns:
        For each direction, its three frames, from mouth open to closed.
    """
    sprites: dict[Direction, list[pygame.Surface]] = {}
    for direction in Direction:
        folder = ASSETS / f"pacman-{direction.name.lower()}"
        frames: list[pygame.Surface] = []
        for number in (1, 2, 3):
            image = pygame.image.load(folder / f"{number}.png")
            frames.append(resize_image(image, cell))
        sprites[direction] = frames
    return sprites


class GameScreen(Screen):
    """Shows the first level: maze, pac-gums, Pac-Man and level number."""

    def __init__(self, config: Config, width: int, height: int) -> None:
        """Generate the first level and fit it in the window.

        The cell size and the maze position come from maze_layout, so
        the maze is as big as the window allows and centered below the
        HUD, whatever the level size in the configuration.

        Only what stays the same from one game to the next is built
        here: the maze (the first level always uses the configuration
        seed), its surface, Pac-Man's sprites (resized once, because
        resize_image is slow) and the points of each kind of pac-gum.
        The game itself is set up by start(), called at the end.

        Args:
            config: Game configuration loaded from the JSON file.
            width: Width of the window, in pixels.
            height: Height of the window, in pixels.

        Raises:
            MazeError: If the maze generator fails.
        """
        level = config.levels[0]
        self.config = config
        self.maze = make_maze(level["width"], level["height"], config.seed)
        self.layout = maze_layout(len(self.maze[0]), len(self.maze),
                                  width, height,
                                  HUD_HEIGHT, MARGIN)
        self.cell = self.layout.cell
        self.maze_surface = self.build_maze_surface()
        self.pacman_sprites = load_pacman_sprites(self.cell)
        self.points = {
            "pacgum": config.points_per_pacgum,
            "super": config.points_per_super_pacgum,
        }
        self.start()

    def start(self) -> None:
        """Set up a new game on the same maze.

        Pac-Man goes back to the free cell closest to the middle, facing
        right, every pac-gum is put back (none under Pac-Man), the score
        goes back to 0 and result to None (game running). App calls it
        each time Start Game is chosen from the menu.
        """
        self.player = Player(start_cell(self.maze))
        self.respawn()
        self.pellets: Pellets = create_pellets(
            self.maze, self.config.pacgum, self.config.seed,
            self.player.cell
        )
        self.facing = Direction.RIGHT
        self.mouth_time = 0.0
        self.score = 0
        self.lives = self.config.lives
        self.result: State | None = None

    def respawn(self) -> None:
        self.player = Player(start_cell(self.maze))
        self.facing = Direction.RIGHT
        self.mouth_time = 0.0

    def lose_life(self) -> None:
        self.lives -= 1
        if self.lives == 0:
            self.result = State.GAME_OVER
        else:
            self.respawn()

    def build_maze_surface(self) -> pygame.Surface:
        """Draw the whole maze once, so render only copies it.

        The surface starts at the maze's top-left corner; render places
        it at the layout position. It is one pixel wider and taller than
        the cells, so the last east and south walls are not cut off.

        Returns:
            A new surface holding every wall of the maze.
        """
        width = len(self.maze[0]) * self.cell + 1
        height = len(self.maze) * self.cell + 1
        surface = pygame.Surface((width, height))
        for y, row in enumerate(self.maze):
            for x, value in enumerate(row):
                left = x * self.cell
                top = y * self.cell
                draw_cell(surface, value, left, top, self.cell)
        return surface

    def cell_center(self, x: int, y: int) -> tuple[int, int]:
        """Return the pixel at the centre of a cell, on the window.

        Uses the same origin as the maze surface in render, so what is
        drawn at this point lines up with the walls.

        Args:
            x: Column of the cell.
            y: Row of the cell.

        Returns:
            The (x, y) window coordinates of the cell centre.
        """
        half = self.cell // 2
        left = self.layout.left + x * self.cell + half
        top = self.layout.top + y * self.cell + half
        return left, top

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Steer Pac-Man with the arrows or WASD, or leave with Escape.

        A direction key only sets the wanted direction: Player.step
        takes it as soon as no wall blocks it.

        Args:
            event: The pygame event to handle.

        Returns:
            State.MENU when Escape is pressed, otherwise None.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key == pygame.K_ESCAPE:
            return State.MENU
        if event.key in KEY_DIRECTIONS:
            self.player.wanted = KEY_DIRECTIONS[event.key]
        return None

    def update(self, dt: float) -> None:
        """Move Pac-Man, then let him eat the pac-gum on his cell.

        While Pac-Man moves, he faces his direction and his mouth
        animation runs; when a wall stops him, both stay as they are.

        Pellets.eat removes the pac-gum, so it scores only once and is
        no longer drawn. When none is left, result becomes
        State.VICTORY; App sees it and shows the victory screen.

        Args:
            dt: Time elapsed since the last frame, in seconds.
        """
        self.player.update(dt, self.maze)
        if self.player.direction is not None:
            self.facing = self.player.direction
            self.mouth_time += dt
        kind = self.pellets.eat(self.player.cell)
        if kind is not None:
            self.score += self.points[kind]
        if self.pellets.is_empty():
            self.result = State.VICTORY

    def render(self, surface: pygame.Surface) -> None:
        """Draw the maze, the pac-gums, Pac-Man, the level, lives and the score.

        Pac-Man is drawn between his cell and the next one, using his
        direction and progress, so he glides instead of jumping. The
        score is aligned on the right edge, at the same distance as
        the level label from the left edge.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        surface.blit(self.maze_surface, (self.layout.left, self.layout.top))
        dot_radius = max(1, self.cell // 10)
        super_radius = max(2, self.cell // 4)
        for x, y in self.pellets.dots:
            cx, cy = self.cell_center(x, y)
            draw_circle(surface, cx, cy, dot_radius, PACGUM_COLOR)
        for x, y in self.pellets.super_dots:
            cx, cy = self.cell_center(x, y)
            draw_circle(surface, cx, cy, super_radius, SUPER_PACGUM_COLOR)
        draw_text(surface, MARGIN + 4, 10, "LEVEL 1", TEXT_COLOR, TEXT_SCALE)
        lives_text = f"LIVES {self.lives}"
        lives_x = (surface.get_width() - text_width(lives_text, TEXT_SCALE)) // 2
        draw_text(surface, lives_x, 10, lives_text, TEXT_COLOR, TEXT_SCALE)
        score_text = f"SCORE {self.score}"
        score_x = (surface.get_width() - MARGIN - 4 - text_width(score_text,
                                                                 TEXT_SCALE))
        draw_text(surface, score_x, 10, score_text, TEXT_COLOR, TEXT_SCALE)
        x, y = self.player.cell
        dx, dy = (0, 0)
        if self.player.direction is not None:
            dx, dy = self.player.direction.value
        shift = self.player.progress * self.cell
        left = self.layout.left + x * self.cell + round(dx * shift)
        top = self.layout.top + y * self.cell + round(dy * shift)
        step = int(self.mouth_time * MOUTH_SPEED) % len(MOUTH_CYCLE)
        frame = self.pacman_sprites[self.facing][MOUTH_CYCLE[step]]
        surface.blit(frame, (left, top))
