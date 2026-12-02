"""Instructions screen showing the controls and the rules."""

import pygame

from .base import Screen
from ..state import State
from ...parsing import Config
from ..decor import draw_centered, draw_frame, draw_title


class InstructionsScreen(Screen):
    """Screen listing the game controls, the rules and the points.

    The points and level values are read from the configuration, so the
    screen always matches the loaded config file.
    """

    def __init__(self, config: Config) -> None:
        """Build the lines to display from the configuration.

        Args:
            config: Game configuration loaded from the JSON file.
        """
        self.scale: int = 3
        self.lines: list[str] = [
            "INSTRUCTIONS",
            "",
            "Arrows or WASD : move",
            "Escape : pause",
            "Cheat mode : soon",
            "",
            "Eat every pacgum to clear the level",
            "Avoid the ghosts: they cost you a life",
            "Super-pacgums make ghosts edible",
            "",
            f"Pacgum: {config.points_per_pacgum} points",
            f"Super-pacgum: {config.points_per_super_pacgum} points",
            f"Ghost: {config.points_per_ghost} points",
            f"{len(config.levels)} levels - {config.level_max_time}s each",
        ]

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Go back to the main menu when Escape is pressed.

        Args:
            event: The pygame event to handle.

        Returns:
            State.MENU when Escape is pressed, otherwise None.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key == pygame.K_ESCAPE:
            return State.MENU
        return None

    def render(self, surface: pygame.Surface) -> None:
        """Draw the frame, the first line as a title, then the other lines.

        The title uses draw_title (bigger, with a shadow), like the main
        menu; every other line is centered in white.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        draw_frame(surface)
        draw_title(surface, 40, self.lines[0], (255, 220, 0), 5)
        for index, line in enumerate(self.lines[1:], start=1):
            draw_centered(surface, 40 + index * 32, line,
                          (255, 255, 255), self.scale)
        draw_centered(surface, 530, "Escape : back", (120, 120, 140), 2)
