# Logbook — Pac-Man "Ghosts! More ghosts!"

## Team

- jbordelli
- ajeloyan

Task split, agreed at the start after both of us shared our understanding of the subject:

- jbordelli: `config.json` parsing, in-game maze display, ghost AI
- ajeloyan: application window and interface, main menu, in-game gameplay (controls and movement)
- Shared: project setup, structure, MLX constraint review (to confirm)

## Roadmap

Status: **Done**, **In progress**, **To check** (written but not tested yet), **To do**.
Difficulty: **Easy**, **Medium**, **Hard**. This is a rough guide: a Hard task can be simplified if time runs short, and the note column says how.
Owner: jbordelli, ajeloyan, or both. "to confirm" means we still need to agree on it.

### Phase 0 — Setup

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 1 | Read the subject and share our understanding | both | Done | Easy | |
| 2 | Split the tasks | both | Done | Easy | |
| 3 | Set up venv, uv, pyproject, Makefile, .gitignore | to confirm | Done | Easy | |
| 4 | Integrate the mazegenerator wheel, unmodified | to confirm | Done | Medium | path in `[tool.uv.sources]` |
| 5 | Keep the logbook up to date | both | In progress | Easy | |

### Phase 1 — Configuration

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 6 | Parse `config.json`, skip `#` comment lines | jbordelli | Done | Medium | |
| 7 | Validate values, warn without crashing | jbordelli | Done | Medium | accepts `"42"` |
| 8 | Handle missing or invalid file cleanly | jbordelli | To check | Medium | |
| 9 | Document config keys and defaults in README | to confirm | To do | Easy | |

### Phase 2 — Window and drawing

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 10 | Launcher `pac-man.py` and `src/` structure | ajeloyan | Done | Easy | |
| 11 | Application window | ajeloyan | Done | Easy | |
| 12 | Bitmap font and pixel drawing (`canvas.py`, `font.py`) | jbordelli | Done | Medium | no `pygame.font` |
| 13 | Check that every pygame call is MLX-equivalent | both | To check | Medium | list them in README; menu, instructions, highscores, end screens and `app.py` no longer use `pygame.font` or `pygame.time` |

### Phase 3 — Menu

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 14 | Main menu: START GAME, HIGHSCORES, INSTRUCTIONS, QUIT | ajeloyan | Done | Medium | labels follow the subject: View Highscores, Exit; Start Game leads nowhere until the game screen exists |
| 15 | Instructions screen | ajeloyan | Done | Easy | values read from the config; cheat mode line still a placeholder |
| 16 | Highscores screen | ajeloyan | Done | Easy | |

### Phase 4 — Level

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 17 | Generate and display the maze | jbordelli | Done | Medium | |
| 18 | Show the level number over the maze | jbordelli | Done | Easy | |
| 19 | Pac-gums and super pac-gums on the board | jbordelli | To do | Medium | logic in `game/pellets.py` |
| 20 | Win the level when all pac-gums are eaten | to confirm | To do | Easy | needs #19 |
| 21 | HUD: score, lives, time left | to confirm | To do | Easy | uses the font |
| 22 | Decide what happens when the timer runs out | to confirm | To do | Easy | subject leaves it open |

### Phase 5 — Player

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 23 | Player movement and wall collisions | ajeloyan | Done | Medium | to confirm |
| 24 | Smooth movement (interpolation, held keys) | ajeloyan | Done | Hard | |
| 25 | Death, lost life, respawn | ajeloyan | To do | Medium | |

### Phase 6 — Ghosts

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 26 | Ghost AI, four personalities | jbordelli | Done | Hard | logic only, tests to add |
| 27 | Draw ghosts, with chase, frightened and eaten modes | jbordelli | To do | Medium | |
| 28 | Collisions between player and ghosts | both | To do | Medium | |
| 29 | BFS pathing around walls | jbordelli | To do | Hard | optional, the limit is documented |

### Phase 7 — Score and highscores

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 30 | Score: pac-gum, super pac-gum, ghost | to confirm | To do | Easy | |
| 31 | Save and load highscores as JSON, robust to file errors | ajeloyan | Done | Medium | `game/highscores.py`; checked with a script, pytest tests still to write (#38) |
| 32 | Name entry: 10 characters max, alphanumeric and spaces | ajeloyan | Done | Medium | in `ui/screens/end_screen.py` |

### Phase 8 — Game flow

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 33 | Next level keeps score and lives | to confirm | To do | Medium | |
| 34 | Game over and win screens | ajeloyan | In progress | Medium | screens done; not reachable yet, the game screen must call `start(score)` |
| 35 | Pause menu (P): resume or back to menu | to confirm | To do | Easy | key to agree on: the instructions screen currently says Escape |
| 36 | At least 10 levels, first one from seed 42 | to confirm | To do | Easy | |
| 37 | Cheat mode: invincibility, level skip, ghost freeze, extra lives, speed | both | To do | Medium | for peer review |

### Phase 9 — Quality

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 38 | pytest tests on the game logic | both | To do | Medium | |
| 39 | flake8 and mypy pass | both | In progress | Easy | `make lint` passes on 2026-12-01; to keep checking before each commit |
| 40 | Makefile: install, run, debug, clean, lint | to confirm | To check | Easy | |
| 41 | Complete `.gitignore` (`dist/`, `*.egg-info/`, `highscore.json`) | to confirm | In progress | Easy | `highscore.json` added; `dist/`, `build/`, `*.egg-info/` still missing |

### Phase 10 — Documentation and delivery

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 42 | README: sections required by the subject, AI usage declared | both | To do | Medium | |
| 43 | Acceptance test plan: features tested, bugs found and fixed | both | To do | Medium | |
| 44 | Packaging script or spec at repo root, unlisted build on Itch.io or Steam | both | To do | Hard | needs a working game first |
| 45 | In-package instructions: controls, options, configuration | both | To do | Easy | |

---

## How to use

One entry per work session, most recent at the bottom. Each entry answers five questions: who did it, what was done, what was decided, what blocked us and how we solved it, what was tested. Dates to be filled in.

Template to copy for each session:

```
## YYYY-MM-DD — short title
- Who:
- Done:
- Decided:
- Blocked / solution:
- Tested:
- Next step:
```

---

## (date to fill in) — Shared understanding and task split
- Who: jbordelli, ajeloyan
- Done: read the subject together, shared our understanding of it, split the tasks (see Team above).
- Decided: split as listed above.
- Blocked / solution: none.
- Tested: not applicable.
- Next step: start the individual tasks.

## (date to fill in) — Configuration parsing
- Who: jbordelli
- Done: full parsing of `config.json`: comment lines (`#`) skipped, values checked against bounds, warnings for non-conforming values without crashing.
- Decided: no `logging` module (project requirement), warnings written with `print(..., file=sys.stderr)`. Identifiers in English. Numeric strings such as `"42"` are accepted.
- Blocked / solution: a typo in a key (`"livse"`) went through silently. Added a check for unknown keys. Several typos and indentation errors in the first drafts, fixed.
- Tested: valid `config.json` loads without warnings; wrong values are reported without crashing.
- Next step: application interface.

## (date to fill in) — Project setup and mazegenerator integration
- Who: (to confirm)
- Done: venv created with `uv`, `pyproject.toml`, `Makefile`, `.gitignore`, `.python-version` (3.14). Wheel `mazegenerator-2.1.0-py3-none-any.whl` placed at the root and declared with `[tool.uv.sources]`. Studied how it works: `maze[y][x]`, walls N=1, E=2, S=4, W=8, "42" pillar = 15.
- Decided: `uv` for dependencies, `pygame-ce` as the graphics library. The wheel is not modified. Its package README is wrong (`width=`/`height=` raises a TypeError), so we follow the actual code.
- Blocked / solution: `uv sync` failed with "Expected a Python module at src/pacman/__init__.py". Solution: `[tool.uv] package = false`, removed `[build-system]` and `[project.scripts]`. Then "Distribution not found at vendor/…": the path in `pyproject.toml` did not match the wheel at the root. Fixed.
- Tested: `uv sync` passes; maze generated from a test script.
- Next step: configuration parsing.

## (date to fill in) — Project structure
- Who: (to confirm)
- Done: code moved into `src/`, `pac-man.py` reduced to a three-line launcher, game logic separated from drawing (`game/` and `ui/`).
- Decided: `game/` never imports pygame, only `ui/` does. This lets logic tests run without a window.
- Blocked / solution: `ImportError: attempted relative import with no known parent package` when the code was pasted into `pac-man.py`. Solution: startup code moved into `src/main.py`, and the launcher only calls `main()`.
- Tested: `make run` starts the program.
- Next step: application interface.

## (date to fill in) — Application interface
- Who: ajeloyan
- Done: application window and interface built.
- Decided: window and drawing limited to pygame functions equivalent to the MLX.
- Blocked / solution: (to fill in)
- Tested: (to fill in)
- Next step: main menu.

## (date to fill in) — Main menu
- Who: ajeloyan
- Status: in progress.
- Done: menu being built, with `START GAME`, `HIGHSCORES`, `INSTRUCTIONS`, `QUIT`.
- Decided: (to fill in)
- Blocked / solution: (to fill in)
- Tested: (to fill in)
- Next step: in-game maze display.

## (date to fill in) — In-game maze display
- Who: jbordelli
- Done: maze generated from the configuration and displayed in the game window.
- Decided: walls drawn once into a surface, then copied to the screen each frame.
- Blocked / solution: outer walls were clipped by the window edge. Added a 4-pixel margin.
- Tested: maze fully visible for the first level. (to confirm for the others)
- Next step: in-game gameplay.

## (date to fill in) — In-game gameplay
- Who: ajeloyan
- Done: player movement and keyboard controls.
- Decided: keys tracked with `KEYDOWN` and `KEYUP`, movement drawn with interpolation between cells.
- Blocked / solution: movement was jerky (one cell at a time, key read only on press). Fixed with interpolation and held-key tracking.
- Tested: continuous movement with the keyboard. (to confirm)
- Next step: ghost AI.

## (date to fill in) — Ghost AI
- Who: jbordelli
- Done: four ghosts, each with its own personality. Blinky chases the player, Pinky aims four cells ahead of the player, Inky is computed from Blinky's position, Clyde chases from afar and retreats when close. Modes: chase, frightened, eaten.
- Decided: greedy movement (pick the direction that gets closest to the target). Simple, but it ignores walls.
- Blocked / solution: `TypeError` on `Ghost(... kind=...)` because the `kind` field was missing from the dataclass. Added.
- Known limitation: Manhattan distance ignores walls. A BFS (breadth-first search) would fix this, planned for later.
- Tested: target tests planned in `tests/test_targets.py`. (to confirm)
- Next step: (to fill in)

## (date to fill in) — MLX constraint
- Who: (shared, to confirm)
- Done: the subject allows only pygame functions equivalent to the MLX. Calls replaced: `pygame.draw` by our own pixel drawing functions (`ui/canvas.py`), `pygame.key.get_pressed` by held-key tracking, `pygame.time.Clock` by `time.monotonic`, `pygame.font` by our own bitmap font (`ui/font.py`).
- Decided: pygame-ce kept for the window, surfaces and events, and nothing else.
- Tested: (to fill in, check with the evaluator if needed)

## (date to fill in) — Score, lives, highscores
- Who: (to confirm)
- Done: score, lives and time shown in the HUD (top information bar). Highscores saved as JSON (10 entries maximum, names up to 10 ASCII characters). A ghost collision costs a life.
- Decided: lives reset at each level for now.
- Blocked / solution: (to fill in)
- Tested: (to fill in)
- Next step: (to fill in)

---

## (date to fill in) — Level display in the app
- Who: jbordelli
- Status: in progress.
- Done: (to fill in)
- Decided: (to fill in)
- Blocked / solution: (to fill in)
- Tested: (to fill in)
- Next step: (to fill in)

## 2026-12-01 — Bitmap font in the menu and instructions screens
- Who: ajeloyan
- Done: `main_menu.py` and `instructions.py` drew their text with `pygame.font`, against our MLX decision. Both now use `draw_text` and `text_width` from `ui/font.py`. Menu label "Highscores" renamed "View Highscores", as in the subject. Instruction lines rewritten to use only characters the font has (no `/`, `,` or `?`).
- Decided: keep the bitmap font rather than `pygame.font`. `mlx_string_put` exists, so `pygame.font` could be argued for, but its sizes, anti-aliasing and rendering to a surface go beyond the MLX, and we had already agreed on the bitmap font.
- Blocked / solution: arguments passed to `draw_text` in the wrong order (text before x and y), which crashed with `AttributeError`. An editor autocompletion kept suggesting that wrong order. Fixed by following the signature in `font.py`; mypy reports this kind of mistake.
- Tested: `make lint` passes. Both screens rendered to images and checked: text centered, nothing cut, no missing character. Render time about 3 ms (menu) and 7 ms (instructions), under the 16 ms of a 60 FPS frame.
- Next step: remove `pygame.time.Clock`.

## 2026-12-01 — Main loop timing without pygame.time.Clock
- Who: ajeloyan
- Done: removed `pygame.time.Clock` from `ui/app.py` (no MLX equivalent). The main loop now measures time with `time.monotonic()` and waits with `time.sleep()` to stay at 60 FPS (`FPS` and `FRAME_TIME` constants). Each frame computes `dt` (time since the previous frame, in seconds), and the new `App.update(dt)` passes it to `Screen.update(dt)` of the current screen. Loop order: events, update, render.
- Decided: `time.monotonic()` rather than `time.time()`, because it never goes back when the system clock changes. `dt` is capped at 0.1 s so that a frozen window (window moved, lag) does not make Pac-Man or the ghosts jump through walls on the next frame.
- Blocked / solution: `App.update` was first written without the `dt` parameter, which mypy reported (`Missing positional argument "dt"`). Fixed by passing `dt` through.
- Tested: `make lint` passes. Main loop run headless for 2 seconds: 121 frames (about 60 FPS), maximum `dt` 0.0169 s.
- Next step: catch `pygame.error` and Ctrl+C in `pac-man.py` (no traceback), then the highscores screen.

## 2026-12-01 — No traceback at startup or on Ctrl+C
- Who: ajeloyan
- Done: in `pac-man.py`, creating and running the app is wrapped in `try/except`: `KeyboardInterrupt` prints a short message, `pygame.error` and any other `Exception` print a clear message and exit with code 1, and `finally` calls `pygame.quit()`. In `app.py`, `pygame.init()` replaced by `pygame.display.init()`.
- Decided: the last `except Exception` is a safety net so the evaluator never sees a traceback; the error message is still printed. Only the display module is initialized because we use no sound, which also matches the MLX.
- Blocked / solution: on WSL, `pygame.init()` started the audio module and printed `ALSA lib ... [error.core]` lines (no sound card). Not an error of ours, but misleading during a review; gone with `pygame.display.init()`.
- Tested: Ctrl+C during startup and while running, with and without `make`: only "Interrupted, bye!" is printed.
- Next step: highscores.

## 2026-12-01 — Highscores: storage, screen, name entry
- Who: ajeloyan
- Done:
  - `game/highscores.py` (no pygame): `Score` dataclass with `is_valid_name` and `is_valid_score`, and `Highscores` with `load`, `is_highscore`, `add` and `save`. Top 10 kept, sorted from best to worst.
  - `ui/screens/highscores.py`: top 10 in aligned columns, "No highscores yet" when empty, Escape back to the menu.
  - `ui/screens/end_screen.py`: one `EndScreen` class used for both game over and victory (`won` parameter). `start(score)` resets the name and shows the name entry only if the score enters the top 10. Enter saves, Escape skips, Backspace erases.
  - `App` creates one `Highscores` object, loads it at startup and passes it to both screens.
- Decided:
  - Storage: JSON list of `{"name", "score"}` in the file named by `highscore_filename`. Missing file means an empty table, silently. Unreadable file, invalid JSON or wrong root type: warning on stderr and empty table. Invalid entries are skipped one by one; the valid ones are kept.
  - Names: 1 to 10 characters, ASCII letters, digits and spaces only, not only spaces; stored in uppercase, as displayed. `isascii()` added to `isalnum()` because `isalnum()` alone accepts letters such as `é`, which the font cannot draw.
  - Scores: `type(score) is int`, not `isinstance`, because `True` is an `int` in Python.
  - Ties: a new score must be strictly higher than the 10th to enter; on equal scores the older one stays first (stable sort).
  - Screens share the same `Highscores` object, so a new score shows up without reloading the file.
  - Name typed with `event.key` (key code, like the MLX key hook) rather than `event.unicode` (SDL text input, no MLX equivalent).
  - `is_valid_name` and `is_valid_score` return `TypeGuard[str]` and `TypeGuard[int]` so mypy knows the type after the check.
- Blocked / solution: validation first written as instance methods, which needed a `Score` built from unchecked data and could crash on `"name": 42`; changed to static methods called before building the object. Wrong import (`..fonts` instead of `..font`) crashed `make run`. Names were first saved in lowercase while shown in uppercase; fixed with `.upper()`.
- Tested (script and manual runs, no pytest yet): load on valid, broken, non-UTF-8, non-list, missing file and directory path; top 10 limit, ties, invalid names and scores, save then reload; save to a read-only folder and to a directory path (warning, no crash); key presses on the end screen (length limit, Backspace, ignored keys, empty name refused, Escape does not save). Highscores and end screens checked in `make run`, the end screen through a temporary start state since no game screen exists yet.
- Next step: pytest tests for `game/highscores.py`; the game screen must call `start(score)` and switch to `GAME_OVER` or `VICTORY`.

## Notes
- AI assistance: Claude (Anthropic) was used to explain concepts and draft parts of the code. This must be declared in the README, as the subject requires.

## Old to-do list (replaced by the Roadmap above)
- Win condition: no pac-gums left on the board.
- Level progression keeping lives and score.
- Pause menu (P key).
- BFS for ghosts.
- Logic tests with pytest (`tests/`).
- Fill in `README.md` (sections required by the subject).
- Complete `.gitignore`: `dist/`, `*.egg-info/`, `highscore.json`.
