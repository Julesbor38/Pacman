"""Game over and victory screens, with the highscore name entry."""

import pygame

from .base import Screen
from ..font import draw_text, text_width
from ..state import State
from ...game.highscores import MAX_NAME_LENGTH, Highscores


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
        self.score = score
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
            return chr(key)
        if pygame.K_0 <= key <= pygame.K_9:
            return chr(key)
        if key == pygame.K_SPACE:
            return " "
        return ""
    
    def render(self, surface: pygame.Surface) -> None:
        """Draw the title, the final score and the name entry or a hint.

        The name is padded with dots up to MAX_NAME_LENGTH, so the
        player sees the room left and the line does not move.

        Args:
            surface: The surface to draw on.
        """
        surface.fill((0, 0, 0))
        lines = ["VICTORY!" if self.won else "GAME OVER"]
        if self.won:
            lines.append("Congratulations!")
        lines += ["", f"Score: {self.score}", ""]
        if self.entering:
            lines += [
                "New highscore! Enter your name:",
                self.name.ljust(MAX_NAME_LENGTH, "."),
                "",
                "Enter : save - Escape : skip",
            ]
        else:
            lines += ["Not in the top 10", "", "Press Enter to continue"]

        for index, line in enumerate(lines):
            color = (255, 255, 0) if index == 0 else (255, 255, 255)
            y = 80 + index * 36
            x = (surface.get_width() - text_width(line, self.scale)) // 2
            draw_text(surface, x, y, line, color, self.scale)
