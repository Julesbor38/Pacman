"""Pause screen: a small menu drawn over the frozen game."""

import pygame

from .base import Screen
from .game import GameScreen
from ..canvas import Color, draw_line, fill_rect
from ..decor import draw_centered
from ..state import State

YELLOW: Color = (255, 220, 0)
GREY: Color = (120, 120, 140)
BOX_COLOR: Color = (0, 0, 0)
BORDER_COLOR: Color = (40, 60, 255)

BOX_WIDTH = 360
BOX_HEIGHT = 240
TITLE_Y = 30
TITLE_SCALE = 5
OPTIONS_Y = 105
OPTIONS_STEP = 45
OPTIONS_SCALE = 3
HINT_SCALE = 2


class PauseScreen(Screen):
    """Small menu over the game: Resume or go back to the main menu.

    The game stays visible behind the box, as it was when the pause
    was opened. Nothing moves and the timer stops, because App only updates
    the screen of the current state, and the pause screen has nothing to
    update. Going back to State.PLAYING from here goes on with the same
    game: App starts a new one only when Start Game is chosen in the
    main menu.
    """

    def __init__(self, game: GameScreen) -> None:
        """Keep the game to draw behind the box, and build the box.

        Args:
            game: The game screen, drawn as it is under the pause menu.
        """
        self.game = game
        self.options: list[tuple[str, State]] = [
            ("Resume", State.PLAYING),
            ("Main Menu", State.MENU),
        ]
        self.selected = 0
        self.box = self.build_box()

    def build_box(self) -> pygame.Surface:
        """Draw the parts of the box that never change, once.

        fill_rect fills the box pixel by pixel, which is too slow to do
        at each frame; render only copies this surface. Only the options,
        whose colour depends on the selection, are drawn at each frame.

        Returns:
            A surface holding the black box, its border, the title and
            the hint.
        """
        box = pygame.Surface((BOX_WIDTH, BOX_HEIGHT))
        fill_rect(box, 0, 0, BOX_WIDTH, BOX_HEIGHT, BOX_COLOR)
        right = BOX_WIDTH - 1
        bottom = BOX_HEIGHT - 1
        draw_line(box, 0, 0, right, 0, BORDER_COLOR)
        draw_line(box, 0, bottom, right, bottom, BORDER_COLOR)
        draw_line(box, 0, 0, 0, bottom, BORDER_COLOR)
        draw_line(box, right, 0, right, bottom, BORDER_COLOR)
        draw_centered(box, TITLE_Y, "Paused", YELLOW, TITLE_SCALE)
        draw_centered(box, BOX_HEIGHT - 30, "P - Escape : resume", GREY,
                      HINT_SCALE)
        return box

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Move the selection, confirm it, or resume with P or Escape.

        The selection goes back to Resume when the pause is left, so
        the next pause starts on it.

        Args:
            event: The pygame event to handle.

        Returns:
            The state of the selected option when Enter is pressed,
            State.PLAYING when P or Escape is pressed, otherwise None.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(self.options)
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(self.options)
        elif event.key == pygame.K_RETURN:
            choice = self.options[self.selected][1]
            self.selected = 0
            return choice
        elif event.key in (pygame.K_ESCAPE, pygame.K_p):
            self.selected = 0
            return State.PLAYING
        return None

    def render(self, surface: pygame.Surface) -> None:
        """Draw the frozen game, the box in the middle and the options.

        The selected option is drawn in yellow, the other one in grey.

        Args:
            surface: The surface to draw on.
        """
        self.game.render(surface)
        left = (surface.get_width() - BOX_WIDTH) // 2
        top = (surface.get_height() - BOX_HEIGHT) // 2
        surface.blit(self.box, (left, top))
        for index, (text, _) in enumerate(self.options):
            color = YELLOW if index == self.selected else GREY
            y = top + OPTIONS_Y + index * OPTIONS_STEP
            draw_centered(surface, y, text, color, OPTIONS_SCALE)
