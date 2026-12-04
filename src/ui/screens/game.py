"""Game screen: draws the first level with its pac-gums."""

import pygame

from ...game.pellets import Pellets, create_pellets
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
from ..font import draw_text
from ..state import State
from .base import Screen

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
MAX_CELL_SIZE = 24
MARGIN = 4
HUD_HEIGHT = 40
TEXT_SCALE = 3
WALL_COLOR: Color = (33, 33, 255)
PILLAR_COLOR: Color = (60, 60, 60)
TEXT_COLOR: Color = (255, 255, 255)
PACGUM_COLOR: Color = (255, 184, 151)
SUPER_PACGUM_COLOR: Color = (255, 255, 255)


def fit_cell_size(columns: int, rows: int) -> int:
    """Return the largest cell size that fits the window."""
    fit_x = (WINDOW_WIDTH - 2 * MARGIN) // columns
    fit_y = (WINDOW_HEIGHT - HUD_HEIGHT - 2 * MARGIN) // rows
    return max(8, min(MAX_CELL_SIZE, fit_x, fit_y))


def draw_cell(
    surface: pygame.Surface, value: int, left: int, top: int, cell: int
) -> None:
    """Draw the walls (or the 42 pillar) of one cell."""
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


class GameScreen(Screen):
    """Shows the first level: the maze, its pac-gums and its number."""

    def __init__(self, config: Config) -> None:
        """Generate the first level from the configuration."""
        level = config.levels[0]
        self.maze = make_maze(level["width"], level["height"], config.seed)
        self.cell = fit_cell_size(len(self.maze[0]), len(self.maze))
        self.maze_surface = self.build_maze_surface()
        self.pellets: Pellets = create_pellets(
            self.maze, config.pacgum, config.seed
        )

    def build_maze_surface(self) -> pygame.Surface:
        """Draw the whole maze once, so render only copies it."""
        width = len(self.maze[0]) * self.cell + 2 * MARGIN
        height = len(self.maze) * self.cell + 2 * MARGIN
        surface = pygame.Surface((width, height))
        for y, row in enumerate(self.maze):
            for x, value in enumerate(row):
                left = MARGIN + x * self.cell
                top = MARGIN + y * self.cell
                draw_cell(surface, value, left, top, self.cell)
        return surface

    def cell_center(self, x: int, y: int) -> tuple[int, int]:
        """Return the pixel at the centre of a cell, on the window."""
        half = self.cell // 2
        left = MARGIN + x * self.cell + half
        top = HUD_HEIGHT + MARGIN + y * self.cell + half
        return left, top

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Go back to the main menu when Escape is pressed."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return State.MENU
        return None

    def render(self, surface: pygame.Surface) -> None:
        """Draw the maze, the pac-gums and the level label."""
        surface.fill((0, 0, 0))
        surface.blit(self.maze_surface, (0, HUD_HEIGHT))
        dot_radius = max(1, self.cell // 10)
        super_radius = max(2, self.cell // 4)
        for x, y in self.pellets.dots:
            cx, cy = self.cell_center(x, y)
            draw_circle(surface, cx, cy, dot_radius, PACGUM_COLOR)
        for x, y in self.pellets.super_dots:
            cx, cy = self.cell_center(x, y)
            draw_circle(surface, cx, cy, super_radius, SUPER_PACGUM_COLOR)
        draw_text(surface, MARGIN + 4, 10, "LEVEL 1", TEXT_COLOR, TEXT_SCALE)
