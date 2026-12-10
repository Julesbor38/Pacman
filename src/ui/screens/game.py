"""Game screen: the levels, with Pac-Man, ghosts, pac-gums and HUD."""

import math
import random
from pathlib import Path

import pygame

from ...game.cheats import FAST_FACTOR, Cheats
from ...game.ghost import (
    FRIGHTENED_TIME,
    GHOST_CLASSES,
    GHOST_KINDS,
    GhostMode,
    corner_spawn_cells,
)
from ...game.pellets import Cell, Pellets, create_pellets
from ...game.player import PLAYER_SPEED, Direction, Player, start_cell
from ...maze import (
    PILLAR_42,
    WALL_EAST,
    WALL_NORTH,
    WALL_SOUTH,
    WALL_WEST,
    make_maze,
)
from ...parsing import Config
from ..canvas import Color, draw_circle, draw_line, put_pixel, fill_rect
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

CHEAT_KEYS = {
    pygame.K_F1: "invincible",
    pygame.K_F2: "ghosts_frozen",
    pygame.K_F3: "timer_frozen",
    pygame.K_F4: "fast_pacman",
}

MOUTH_CYCLE = (0, 1, 2, 1)
MOUTH_SPEED = 12
HUD_TEXT_Y = 10
HUD_GAP = 18
LIFE_ICON_SIZE = 26
MAX_LIFE_ICONS = 3
TIME_BAR_WIDTH = 160
TIME_BAR_HEIGHT = 12
DANGER_TIME = 10
TIME_BAR_BACK: Color = (30, 30, 60)
TIME_WARNING_COLOR: Color = (255, 220, 0)
TIME_DANGER_COLOR: Color = (255, 60, 60)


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


def load_ghost_sprites(cell: int) -> dict[str, pygame.Surface]:
    """Load the sprite of each ghost, fitted to a cell.

    Read from assets/ghosts/<kind>.png and resized once here.

    Args:
        cell: Side of a maze cell, in pixels.

    Returns:
        The sprite of each ghost kind, by name.
    """
    sprites: dict[str, pygame.Surface] = {}
    for kind in GHOST_KINDS:
        image = pygame.image.load(ASSETS / "ghosts" / f"{kind}.png")
        sprites[kind] = resize_image(image, cell)
    blue = pygame.image.load(ASSETS / "ghosts" / "blue_ghost.png")
    sprites["frightened"] = resize_image(blue, cell)
    return sprites


class GameScreen(Screen):
    """Shows the current level: maze, pac-gums, Pac-Man, ghosts and HUD."""

    def __init__(self, config: Config, width: int, height: int) -> None:
        """Keep the configuration and window size, then start a game.

        Only what stays the same for the whole game is built here: the
        life icon and the points of each kind of pac-gum. Everything
        that depends on the level (maze, sprites fitted to its cells,
        ghosts) is built by load_level, called through start() at the
        end, so the screen is ready to draw at once.

        Args:
            config: Game configuration loaded from the JSON file.
            width: Width of the window, in pixels.
            height: Height of the window, in pixels.

        Raises:
            MazeError: If the maze generator fails.
        """
        self.config = config
        self.width = width
        self.height = height
        icon = pygame.image.load(ASSETS / "pacman-right" / "1.png")
        self.life_icon = resize_image(icon, LIFE_ICON_SIZE)
        self.points = {
            "pacgum": config.points_per_pacgum,
            "super": config.points_per_super_pacgum,
        }
        self.cheats = Cheats()
        self.start()

    def load_level(self, index: int) -> None:
        """Build a level of the configuration and put everyone in place.

        The first level always uses the configuration seed, so it is the
        same at each game; the next ones use a random seed (1 to
        2**31 - 1, the same bounds as the config), so they change each
        time. The cell size and the maze position come from maze_layout,
        so the maze fits the window whatever the level size. The
        sprites are resized again here, because the cell size changes
        when the levels have different sizes. Then respawn places Pac-Man
        and the ghosts and restarts the timer, and every pac-gum is put
        back (none under Pac-Man). The score and the lives are not
        touched: they go on from one level to the next.

        Args:
            index: Position of the level in config.levels, from 0.

        Raises:
            MazeError: If the maze generator fails.
        """
        self.level = index
        level = self.config.levels[index]
        if index == 0:
            seed = self.config.seed
        else:
            seed = random.randint(1, 2**31 - 1)
        self.maze = make_maze(level["width"], level["height"], seed)
        self.layout = maze_layout(len(self.maze[0]), len(self.maze),
                                  self.width, self.height, HUD_HEIGHT,
                                  MARGIN)
        self.cell = self.layout.cell
        self.maze_surface = self.build_maze_surface()
        self.pacman_sprites = load_pacman_sprites(self.cell)
        self.ghost_sprites = load_ghost_sprites(self.cell)
        self.ghost_spawns: list[Cell] = corner_spawn_cells(self.maze)
        self.respawn()
        self.pellets: Pellets = create_pellets(
            self.maze, self.config.pacgum, seed, self.player.cell
        )

    def start(self) -> None:
        """Set up a new game from the first level.

        The score goes back to 0, the lives to the configured number,
        and result to None (game running); then load_level(0) builds the
        first level. It is last because it needs nothing from the old
        game. App calls it each time Start Game is chosen from the menu.

        Raises:
            MazeError: If the maze generator fails.
        """
        self.score = 0
        self.lives = self.config.lives
        self.result: State | None = None
        self.load_level(0)

    def respawn(self) -> None:
        """Put Pac-Man and the ghosts back and restart the level timer.

        Used at the start of a game and after each life lost. Pac-Man
        stands still on the free cell closest to the middle, facing
        right; the pac-gums already eaten stay eaten. The four ghosts are
        created again in chase mode on their corner cells, and the
        frightened mode stops.
        """
        self.player = Player(start_cell(self.maze))
        self.facing = Direction.RIGHT
        self.mouth_time = 0.0
        self.time_left = float(self.config.level_max_time)
        self.frightened_left = 0.0
        self.ghosts = [
            ghost_class(cell)
            for ghost_class, cell in zip(GHOST_CLASSES, self.ghost_spawns)
        ]

    def lose_life(self) -> None:
        """Take one life away; respawn, or end the game at zero.

        At zero lives, result becomes State.GAME_OVER and App shows the
        game over screen.
        """
        self.lives -= 1
        if self.lives == 0:
            self.result = State.GAME_OVER
        else:
            self.respawn()

    def next_level(self) -> None:
        """Go to the next level, or win the game after the last one.

        Called when every pac-gum of the level is eaten. The next level
        is built by load_level, which restarts the timer and puts
        Pac-Man and the ghosts back; the score and the lives go on.
        After the last level of the configuration, result becomes
        State.VICTORY and App shows the victory screen.
        """
        if self.level + 1 < len(self.config.levels):
            self.load_level(self.level + 1)
        else:
            self.result = State.VICTORY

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
        """Steer Pac-Man with the arrows or WASD, or pause with P or Escape.

        A direction key only sets the wanted direction: Player.step
        takes it as soon as no wall blocks it. F1, F2 and F3 switch the
        test cheats on or off (see Cheats).

        Args:
            event: The pygame event to handle.

        Returns:
            State.PAUSED when P or Escape is pressed, otherwise None.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key in (pygame.K_ESCAPE, pygame.K_p):
            return State.PAUSED
        if event.key in CHEAT_KEYS:
            name = CHEAT_KEYS[event.key]
            setattr(self.cheats, name, not getattr(self.cheats, name))
            return None
        if event.key == pygame.K_F5:
            self.next_level()
            return None
        if event.key in KEY_DIRECTIONS:
            self.player.wanted = KEY_DIRECTIONS[event.key]
        return None

    def update(self, dt: float) -> None:
        """Run the timer, move Pac-Man and the ghosts, then check contacts.

        The time left goes down first, unless the timer is frozen by a
        cheat: when it reaches 0, a life is lost (see lose_life) and
        nothing else happens in this frame.

        While Pac-Man moves, he faces his direction and his mouth
        animation runs; when a wall stops him, both stay as they are.

        Pellets.eat removes the pac-gum, so it scores only once and is
        no longer drawn. A super pac-gum frightens every ghost for
        FRIGHTENED_TIME seconds.

        Each ghost then aims (Inky needs Blinky's cell) and moves; a ghost
        that would land on a cell another ghost took this frame waits
        (see wait_on_shared_cells). A ghost eaten earlier comes back when
        its hiding time is over, frightened if the frightened mode still
        runs. Then each ghost is checked against Pac-Man. Touching a
        chasing ghost costs a life and ends the frame, unless invincible;
        touching a frightened one gives points_per_ghost and sends it
        home. When no pac-gum is left, next_level goes to the next level,
        or ends the game with a victory after the last one.

        The ghost cheat (ghosts_frozen) stops the ghosts but keeps the
        contact check.

        Args:
            dt: Time elapsed since the last frame, in seconds.
        """
        if not self.cheats.timer_frozen:
            self.time_left -= dt
        if self.time_left <= 0:
            self.lose_life()
            return
        if self.cheats.fast_pacman:
            self.player.speed = PLAYER_SPEED * FAST_FACTOR
        else:
            self.player.speed = PLAYER_SPEED
        self.player.update(dt, self.maze)
        if self.player.direction is not None:
            self.facing = self.player.direction
            self.mouth_time += dt
        self.frightened_left = max(0.0, self.frightened_left - dt)
        kind = self.pellets.eat(self.player.cell)
        if kind is not None:
            self.score += self.points[kind]
        if kind == "super":
            self.frightened_left = FRIGHTENED_TIME
            for ghost in self.ghosts:
                ghost.frighten(self.frightened_left)
        blinky_cell = next(
            (ghost.cell for ghost in self.ghosts if ghost.kind == "blinky"),
            self.player.cell,
        )
        if not self.cheats.ghosts_frozen:
            for ghost in self.ghosts:
                if ghost.is_ready():
                    ghost.revive(self.frightened_left)
            starts = [(g.cell, g.direction, g.progress) for g in self.ghosts]
            for ghost in self.ghosts:
                ghost.aim(self.player.cell, self.facing, blinky_cell)
                ghost.update(dt, self.maze)
            self.wait_on_shared_cells(starts)
        for ghost in self.ghosts:
            touching = ghost.touches(self.player.cell, self.player.direction,
                                     self.player.progress)
            if not touching:
                continue
            if ghost.is_dangerous():
                if not self.cheats.invincible:
                    self.lose_life()
                    return
            elif ghost.mode == GhostMode.FRIGHTENED:
                self.score += self.config.points_per_ghost
                ghost.eaten()
        if self.pellets.is_empty():
            self.next_level()

    def wait_on_shared_cells(
        self, starts: list[tuple[Cell, Direction | None, float]]
    ) -> None:
        """Make a ghost wait a frame when it moves onto another ghost's cell.

        The ghosts have just moved. A ghost that moved onto a cell where
        another visible ghost stands goes back to where it was at the
        start of the frame, so it waits one frame. A ghost that did not
        move is never sent back.

        Args:
            starts: For each ghost, its cell, direction and progress at
                the start of the frame, in the same order as self.ghosts.
        """
        for ghost, start in zip(self.ghosts, starts):
            if not ghost.is_visible() or ghost.cell == start[0]:
                continue
            if any(other is not ghost and other.is_visible()
                   and other.cell == ghost.cell for other in self.ghosts):
                ghost.cell, ghost.direction, ghost.progress = start

    def draw_hud(self, surface: pygame.Surface) -> None:
        """Draw the HUD band above the maze.

        From left to right: the level, the lives (just after it), the
        time bar in the centre of the window, and the score aligned on
        the right edge.

        Args:
            surface: The surface to draw on.
        """
        left = MARGIN + 4
        level_text = f"LEVEL {self.level + 1}"
        draw_text(surface, left, HUD_TEXT_Y, level_text, TEXT_COLOR,
                  TEXT_SCALE)
        self.draw_lives(surface, left + text_width(level_text, TEXT_SCALE) +
                        HUD_GAP)
        self.draw_timer(surface)
        score_text = f"SCORE {self.score}"
        score_x = (surface.get_width() - left - text_width(score_text,
                   TEXT_SCALE))
        draw_text(surface, score_x, HUD_TEXT_Y, score_text, TEXT_COLOR,
                  TEXT_SCALE)

    def draw_lives(self, surface: pygame.Surface, x: int) -> None:
        """Draw one Pac-Man icon per life, or one icon and "X<lives>".

        Up to MAX_LIFE_ICONS lives, each life is an icon. Above that,
        a single icon and the number are shown, so the HUD never runs
        into the time bar (the configuration allows up to 10 lives).

        Args:
            surface: The surface to draw on.
            x: x where the first icon starts.
        """
        icon_y = (HUD_HEIGHT - LIFE_ICON_SIZE) // 2
        if self.lives <= MAX_LIFE_ICONS:
            for _ in range(self.lives):
                surface.blit(self.life_icon, (x, icon_y))
                x += LIFE_ICON_SIZE + 4
        else:
            surface.blit(self.life_icon, (x, icon_y))
            draw_text(surface, x + LIFE_ICON_SIZE + 6, HUD_TEXT_Y,
                      f"X{self.lives}", TEXT_COLOR, TEXT_SCALE)

    def time_color(self) -> Color:
        """Return the colour of the time bar and label.

        Red in the last DANGER_TIME seconds, yellow below a third of
        the level time, white otherwise.

        Returns:
            The RGB colour to use.
        """
        if self.time_left <= DANGER_TIME:
            return TIME_DANGER_COLOR
        if self.time_left <= self.config.level_max_time / 3:
            return TIME_WARNING_COLOR
        return TEXT_COLOR

    def draw_timer(self, surface: pygame.Surface) -> None:
        """Draw the time left as a bar and as minutes:seconds.

        The coloured part of the bar is the share of the level time
        left. The seconds are rounded up, so 0:00 is only shown when the
        time is over. Bar and label are centred together in the window.

        Args:
            surface: The surface to draw on.
        """
        seconds = max(0, math.ceil(self.time_left))
        label = f"{seconds // 60}:{seconds % 60:02d}"
        color = self.time_color()
        label_width = text_width(label, TEXT_SCALE)
        bar_x = (surface.get_width() - TIME_BAR_WIDTH - 12
                 - label_width) // 2
        bar_y = (HUD_HEIGHT - TIME_BAR_HEIGHT) // 2
        ratio = max(0.0, self.time_left) / self.config.level_max_time
        fill_rect(surface, bar_x, bar_y, TIME_BAR_WIDTH, TIME_BAR_HEIGHT,
                  TIME_BAR_BACK)
        fill_rect(surface, bar_x, bar_y, round(TIME_BAR_WIDTH * ratio),
                  TIME_BAR_HEIGHT, color)
        draw_text(surface, bar_x + TIME_BAR_WIDTH + 12, HUD_TEXT_Y, label,
                  color, TEXT_SCALE)

    def render(self, surface: pygame.Surface) -> None:
        """Draw the maze, the pac-gums, the HUD, the ghosts and Pac-Man.

        The HUD is drawn by draw_hud: level and lives on the left, time
        bar in the centre, score on the right.

        Pac-Man is drawn between his cell and the next one, using his
        direction and progress, so he glides instead of jumping; the
        ghosts are drawn the same way, in blue while frightened and not
        at all while eaten. Pac-Man is drawn last, on top of them. The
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
        self.draw_hud(surface)
        for ghost in self.ghosts:
            if not ghost.is_visible():
                continue
            gx, gy = ghost.cell
            gdx, gdy = (0, 0)
            if ghost.direction is not None:
                gdx, gdy = ghost.direction.value
            gshift = ghost.progress * self.cell
            gleft = self.layout.left + gx * self.cell + round(gdx * gshift)
            gtop = self.layout.top + gy * self.cell + round(gdy * gshift)
            key = ("frightened" if ghost.mode == GhostMode.FRIGHTENED
                   else ghost.kind)
            surface.blit(self.ghost_sprites[key], (gleft, gtop))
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
