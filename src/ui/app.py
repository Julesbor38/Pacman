"""Main Pygame window controller."""

import time
import pygame
from .screens.base import Screen
from .screens.main_menu import MainMenu
from .state import State
from .screens.instructions import InstructionsScreen
from ..parsing import Config
from .screens.highscores import HighscoresScreen
from ..game.highscores import Highscores
from .screens.end_screen import EndScreen
from .screens.game import GameScreen
from .screens.pause import PauseScreen

FPS = 60
FRAME_TIME = 1 / FPS
WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 1200


class App:
    """Manage the game window, the main loop and the current screen.

    The app keeps one screen per state and forwards events and drawing
    to the screen of the current state.
    """

    def __init__(self, config: Config,
                 width: int = WINDOW_WIDTH,
                 height: int = WINDOW_HEIGHT) -> None:
        """Initialize Pygame, create the screens and open the window.

        The window size is set only here: the same width and height open
        the window and are passed to the game screen, so the maze is
        always fitted to the real window. The window cannot be resized
        while the game runs, as with the MLX.

        Args:
            config: Game configuration loaded from the JSON file.
            width: Width of the window, in pixels.
            height: Height of the window, in pixels.
        """
        pygame.display.init()
        self.highscores = Highscores(config.highscore_filename)
        self.highscores.load()
        self.game = GameScreen(config, width, height)
        self.victory = EndScreen(self.highscores, won=True)
        self.game_over = EndScreen(self.highscores, won=False)
        self.screens: dict[State, Screen] = {
            State.MENU: MainMenu(),
            State.INSTRUCTIONS: InstructionsScreen(config),
            State.HIGHSCORES: HighscoresScreen(self.highscores),
            State.GAME_OVER: self.game_over,
            State.VICTORY: self.victory,
            State.PLAYING: self.game,
            State.PAUSED: PauseScreen(self.game),
        }
        self.state = State.MENU
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Pac-Man")
        self.running = True

    def handle_events(self) -> None:
        """Read events and forward them to the current screen.

        Closing the window stops the app. When the
        current screen returns a new state, switch to it if its screen
        exists, or stop the app if the state is EXIT. Going from the menu
        to the game starts a new game; coming back to the game from the
        pause goes on with the same one.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            else:
                next_state = self.screens[self.state].handle_event(event)
                if next_state == State.EXIT:
                    self.running = False
                elif next_state in self.screens:
                    if (next_state == State.PLAYING
                            and self.state == State.MENU):
                        self.game.start()
                    self.state = next_state

    def render(self) -> None:
        """Draw the current screen and display the new frame."""
        self.screens[self.state].render(self.screen)
        pygame.display.flip()

    def update(self, dt: float) -> None:
        """Update the current screen, then end the game if it is over.

        The game screen only sets its result; switching to the end
        screen is done here, like every other change of screen.

        Args:
        dt: Time elapsed since the last frame, in seconds.
        """
        self.screens[self.state].update(dt)
        if self.state == State.PLAYING and self.game.result is not None:
            self.end_game(self.game.result)

    def end_game(self, result: State) -> None:
        """Show the end screen matching the result of the game.

        The end screen gets the final score first: it decides there if
        the name entry is shown.

        Args:
            result: State.VICTORY or State.GAME_OVER.
        """
        if result == State.VICTORY:
            end_screen = self.victory
        else:
            end_screen = self.game_over
        end_screen.start(self.game.score)
        self.state = result

    def run(self) -> None:
        """Run the main loop until the user quits.

        Each frame handles the events, updates the current screen with the
        elapsed time, draws it, then waits to stay at FPS frames per second.
        """
        last = time.monotonic()
        while self.running:
            start = time.monotonic()
            dt = min(start - last, 0.1)
            last = start

            self.handle_events()
            self.update(dt)
            self.render()

            elapsed = time.monotonic() - start
            if elapsed < FRAME_TIME:
                time.sleep(FRAME_TIME - elapsed)
        pygame.quit()
