"""Game over and victory screens, with the highscore name entry."""

import pygame

from .base import Screen
from ..decor import draw_centered, draw_frame, draw_title
from ..state import State
from ...game.highscores import MAX_NAME_LENGTH, MAX_SCORE, Highscores


class EndScreen(Screen):
    """End of game screen: final score and highscore name entry.

    The same class is used for the game over screen and the victory
    screen, only the title and the message change. If the score enters
    the top 10, the player types a name (letters, digits and spaces,
    up to MAX_NAME_LENGTH characters) and Enter saves it.
    """

    def __init__(self, highscores: Highscores, won: bool) -> None:
        """Create the screen, with no score until start() is called.

        Args:
            highscores: The highscore table shared with the app.
            won: True for the victory screen, False for game over.
        """
        self.highscores = highscores
        self.won = won
        self.scale: int = 3
        self.score: int = 0
        self.name: str = ""
        self.entering: bool = False

    def start(self, score: int) -> None:
        """Start the end screen with the given score.

        Called by the game just before switching to this screen. The
        name is cleared and the name entry is shown only if the score
        enters the top 10.

        Args:
            score: The final score of the game.
        """
        self.score = min(score, MAX_SCORE)
        self.name = ""
        self.entering = self.highscores.is_highscore(score)

    def handle_event(self, event: pygame.event.Event) -> State | None:
        """Handle key presses for name entry and screen exit.

        Escape goes back to the menu without saving. Enter saves the
        name and goes back to the menu, or stays if the name is empty.
        Backspace removes the last character, and letters, digits and
        space are added while there is room.

        Args:
            event: The pygame event to handle.

        Returns:
            State.MENU when the screen is left, otherwise None.
        """
        if event.type != pygame.KEYDOWN:
            return None
        if event.key == pygame.K_ESCAPE:
            return State.MENU
        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if not self.entering:
                return State.MENU
            if self.highscores.add(self.name, self.score):
                self.highscores.save()
                return State.MENU
            return None
        if not self.entering:
            return None
        if event.key == pygame.K_BACKSPACE:
            self.name = self.name[:-1]
        elif len(self.name) < MAX_NAME_LENGTH:
            char = self._key_to_char(event.key)
            if char:
                self.name += char
        return None

    @staticmethod
    def _key_to_char(key: int) -> str:
        """Convert a pygame key to a character allowed in a name.

        pygame key codes for letters, digits and space are their ASCII
        codes, so chr() gives the character directly. This uses the key
        code, like the MLX key hook, and not the SDL text input.

        Args:
            key: The pygame key code.

        Returns:
            The character, or an empty string for any other key.
        """
        if pygame.K_a <= key <= pygame.K_z:
            return chr(key).upper()
        if pygame.K_0 <= key <= pygame.K_9:
            return chr(key)
        if key == pygame.K_SPACE:
            return " "
        return ""

    def render(self, surface: pygame.Surface) -> None:
        """Draw the frame, the title, the final score and the name entry.

        The name being typed is drawn bigger and in yellow, padded with
        dots up to MAX_NAME_LENGTH, so the player sees the room left and
        the line does not move. The keys to use are shown in grey at the
        bottom, like on the other screens.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        draw_frame(surface)
        title = "VICTORY!" if self.won else "GAME OVER"
        draw_title(surface, 60, title, (255, 220, 0), 7)

        lines = []
        if self.won:
            lines.append("Congratulations!")
        lines += [f"Score: {self.score}", ""]
        if self.entering:
            lines.append("New highscore! Enter your name:")
            hint = "Enter : save - Escape : skip"
        else:
            lines.append("Not in the top 10")
            hint = "Enter : continue"

        for index, line in enumerate(lines):
            draw_centered(surface, 170 + index * 40, line,
                          (255, 255, 255), self.scale)
        if self.entering:
            name_y = 170 + len(lines) * 40 + 10
            draw_centered(surface, name_y,
                          self.name.ljust(MAX_NAME_LENGTH, "."),
                          (255, 220, 0), 4)
        draw_centered(surface, 530, hint, (120, 120, 140), 2)
