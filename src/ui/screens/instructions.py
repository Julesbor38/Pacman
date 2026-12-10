"""Instructions screen showing the controls and the rules."""

import pygame

from .base import Screen
from ..state import State
from ...parsing import Config
from ..decor import draw_centered, draw_frame, draw_title


class InstructionsScreen(Screen):
    """Screen listing the controls, the rules, the points and the cheats.

    The points and level values are read from the configuration, so the
    screen always matches the loaded config file. The cheat keys are
    shown too, so the reviewer knows they exist.
    """

    def __init__(self, config: Config) -> None:
        """Build the lines to display from the configuration.

        lines holds the title and the main text; cheats holds the cheat
        keys, drawn smaller at the bottom so that everything fits in the
        window.

        Args:
            config: Game configuration loaded from the JSON file.
        """
        self.scale: int = 3
        self.lines: list[str] = [
            "INSTRUCTIONS",
            "",
            "Arrows or WASD : move",
            "P or Escape : pause",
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
        self.cheats: list[str] = [
            "Cheats : F1 invincible - F2 freeze ghosts",
            "F3 freeze time - F4 speed - F5 next level",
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
        menu; every other line is centered in white. The cheat keys come
        below, smaller and in yellow, just above the hint.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        draw_frame(surface)
        draw_title(surface, 40, self.lines[0], (255, 220, 0), 5)
        for index, line in enumerate(self.lines[1:], start=1):
            draw_centered(surface, 40 + index * 32, line,
                          (255, 255, 255), self.scale)
        for index, line in enumerate(self.cheats):
            draw_centered(surface, 470 + index * 24, line,
                          (255, 220, 0), 2)
        draw_centered(surface, 530, "Escape : back", (120, 120, 140), 2)
