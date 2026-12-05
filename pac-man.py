"""Entry point: load and check the configuration, then open the app."""

import sys
import pygame
from src.maze import MazeError
from src.parsing import load_config
from src.ui.app import App

USAGE = "Usage: python3 pac-man.py config.json"


def main() -> None:
    """Check the arguments, load the configuration and open the window.

    The program takes exactly one argument, the configuration file;
    otherwise it prints the usage and exits with code 2. Errors from the
    window, the maze generator or the game loop are caught and reported
    with a clear message instead of a traceback (exit code 1).
    """
    if len(sys.argv) != 2:
        print(USAGE, file=sys.stderr)
        sys.exit(2)

    config = load_config(sys.argv[1])
    print("Configuration loaded:")
    print(f"  highscore file : {config.highscore_filename}")
    print(f"  lives          : {config.lives}")
    print(f"  level max time : {config.level_max_time}s")
    print(f"  levels         : {len(config.levels)}")
    try:
        app = App(config)
        app.run()
    except KeyboardInterrupt:
        print("\nInterrupted, bye!", file=sys.stderr)
    except pygame.error as error:
        print(f"Graphics error: {error}", file=sys.stderr)
        sys.exit(1)
    except MazeError as error:
        print(f"Maze error: {error}", file=sys.stderr)
        sys.exit(1)
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        sys.exit(1)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
