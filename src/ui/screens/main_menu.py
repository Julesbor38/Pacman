"""Main menu screen of the game."""
from pathlib import Path
import pygame
from .base import Screen
from ..state import State
from ..canvas import Color
from ..font import text_width
from ..decor import (draw_centered, draw_dots, draw_frame, draw_title,
                     scale_image)

TITLE = "PACMAN"
SPRITE = Path(__file__).parent.parent / "assets" / "pacman-right" / "2.png"

YELLOW: Color = (255, 220, 0)
GREY: Color = (120, 120, 140)

TITLE_Y = 60
TITLE_SCALE = 10
OPTIONS_Y = 230
OPTIONS_STEP = 62
OPTIONS_SCALE = 4
CURSOR_SCALE = 3
CURSOR_GAP = 20
HINT_Y = 530
HINT_SCALE = 2


class MainMenu(Screen):
    """Main menu listing the options the player can choose from.

    The player moves the selection with the arrow keys or W/S
    and confirms with Enter. The selected option is drawn in yellow,
    with the player sprite next to it as a cursor.
    """
    def __init__(self) -> None:
        """Create the menu options, select the first one, load the cursor.

        The background is built on the first render, when the window
        size is known.
        """
        self.options: list[tuple[str, State]] = [
            ("Start Game", State.PLAYING),
            ("View Highscores", State.HIGHSCORES),
            ("Instructions", State.INSTRUCTIONS),
            ("Exit", State.EXIT),
        ]
        self.selected: int = 0
        self.cursor: pygame.Surface = scale_image(
            pygame.image.load(SPRITE), CURSOR_SCALE)
        self.background: pygame.Surface | None = None

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Move the selection or confirm the selected option.

        Args:
            event: The pygame event to handle.

        Returns:
            The state of the selected option when Enter is pressed,
            otherwise None to stay on the menu.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(self.options)
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(self.options)
        elif event.key == pygame.K_RETURN:
            return self.options[self.selected][1]
        elif event.key == pygame.K_ESCAPE:
            return State.EXIT
        return None

    def render(self, surface: pygame.Surface) -> None:
        """Draw the background, the options and the cursor.

        Only the options and the cursor are drawn each frame; the frame,
        title, dots and hint come from the prebuilt background.

        Args:
            surface: The surface to draw on.
        """
        if self.background is None:
            self.background = self._build_background(
                surface.get_width(), surface.get_height())
        surface.blit(self.background, (0, 0))
        for index, (text, _) in enumerate(self.options):
            y = OPTIONS_Y + index * OPTIONS_STEP
            selected = index == self.selected
            draw_centered(surface, y, text, YELLOW if selected else GREY,
                          OPTIONS_SCALE)
            if selected:
                self._draw_cursor(surface, text, y)

    def _draw_cursor(self, surface: pygame.Surface, text: str,
                     y: int) -> None:
        """Draw the cursor sprite on the left of an option.

        Args:
            surface: The surface to draw on.
            text: The selected option, to find where it starts.
            y: Top of the selected option, in pixels.
        """
        text_left = (surface.get_width()
                     - text_width(text, OPTIONS_SCALE)) // 2
        x = text_left - self.cursor.get_width() - CURSOR_GAP
        text_middle = y + 7 * OPTIONS_SCALE // 2
        surface.blit(self.cursor,
                     (x, text_middle - self.cursor.get_height() // 2))

    def _build_background(self, width: int, height: int) -> pygame.Surface:
        """Draw everything that never changes once, on a new surface.

        Args:
            width: Width of the window, in pixels.
            height: Height of the window, in pixels.

        Returns:
            A surface holding the frame, the title, the dots and the hint.
        """
        background = pygame.Surface((width, height))
        draw_frame(background)
        draw_title(background, TITLE_Y, TITLE, YELLOW, TITLE_SCALE)
        dots_y = TITLE_Y + 7 * TITLE_SCALE + 30
        draw_dots(background, dots_y, 180, width - 180)
        draw_centered(background, HINT_Y, "Arrows : move - Enter : select",
                      GREY, HINT_SCALE)
        return background
