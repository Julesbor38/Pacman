"""Highscores screen showing the top 10 scores."""

import pygame

from .base import Screen
from ..font import draw_text, text_width
from ..state import State
from ...game.highscores import Highscores


class HighscoresScreen(Screen):
    """Screen listing the top 10 scores with the player names.

    The screen keeps a reference to the Highscores object shared with
    the app, not a copy, so a score added at the end of a game shows up
    here without reloading the file.
    """

    def __init__(self, highscores: Highscores) -> None:
        """Keep the shared highscore table and set the text size.

        Args:
            highscores: The table loaded by the app at startup.
        """
        self.highscores = highscores
        self.scale: int = 3

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Go back to the main menu when Escape is pressed.

        Args:
            event: The pygame event to handle.

        Returns:
            State.MENU when Escape is pressed, otherwise None.
        """
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return State.MENU
        return None

    def render(self, surface: pygame.Surface) -> None:
        """Draw the title, one centered line per score and a back hint.

        Each score line has a fixed width (rank, name padded to 10
        characters, score), so with the fixed-width bitmap font the
        columns stay aligned. A message is shown when the table is empty.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        lines = ["HIGHSCORES", ""]
        if not self.highscores.scores:
            lines.append("No highscores yet")
        for rank, entry in enumerate(self.highscores.scores, start=1):
            lines.append(f"{rank:>2}. {entry.name:<10} {entry.score:>7}")
        lines += ["", "Press ESC to return to the menu"]
        for index, line in enumerate(lines):
            color = (255, 255, 0) if index == 0 else (255, 255, 255)
            y = 40 + index * 36
            x = (surface.get_width() - text_width(line, self.scale)) // 2
            draw_text(surface, x, y, line, color, self.scale)
