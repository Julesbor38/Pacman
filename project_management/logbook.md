# Logbook — Pac-Man "Ghosts! More ghosts!"

## Team

- jbordelli
- ajeloyan

Task split, agreed at the start after both of us shared our understanding of the subject:

- jbordelli: `config.json` parsing, maze and pac-gums on the game screen, ghost AI
- ajeloyan: application window and interface, main menu, highscores and end screens, highscore saving
- Shared: project setup, structure, MLX constraint review, cleanup
- Player movement: ajeloyan (decided on 2026-12-04; an earlier version by jbordelli was not kept).

## Status at a glance (2026-12-04)

- **On GitHub (`origin/main`)**: main menu, instructions screen, highscores screen, end screens with name entry, highscore file handling, the application loop with `update(dt)`, `Start Game` opening the game screen, maze and pac-gums on the game screen (maze fitted to the window, window size set in one place), single level size for all 10 levels, maze generator errors handled, config and highscore files robust to invalid content, highscore file never overwrites another file.
- **Done locally by jbordelli, not pushed yet**: board helpers (`game/board.py`), Pac-Man sprites.
- **Next**: player movement (ajeloyan).
- **Still missing**: win and lose flow, score and HUD, ghosts on screen, pause, cheat mode, level progression, tests.

## Roadmap

Status: **Done**, **Done (not pushed)**, **In progress**, **To check** (written but not tested or not on GitHub), **To do**.
Difficulty: **Easy**, **Medium**, **Hard**. A Hard task can be simplified if time runs short.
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
| 9 | Document config keys and defaults in README | both | To do | Easy | `levels` has one entry, used for all levels |

### Phase 2 — Window and drawing

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 10 | Launcher `pac-man.py` and `src/` structure | to confirm | Done | Easy | |
| 11 | Application window | ajeloyan | Done | Easy | |
| 12 | Bitmap font and pixel drawing | jbordelli | Done | Medium | no `pygame.font` |
| 13 | Check that every pygame call is MLX-equivalent | both | In progress | Medium | no `pygame.font`, `pygame.time` or `pygame.transform` in `src/` on 2026-12-04 |

### Phase 3 — Menu

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 14 | Main menu: Start Game, View Highscores, Instructions, Exit | ajeloyan | Done | Medium | Start Game opens the game screen |
| 15 | Instructions screen | ajeloyan | Done | Easy | |
| 16 | Highscores screen | ajeloyan | Done | Easy | |

### Phase 4 — Level

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 17 | Generate and display the maze | jbordelli | Done | Medium | `maze.py` and `ui/screens/game.py` on GitHub; `game/board.py` version not pushed |
| 18 | Show the level number over the maze | jbordelli | Done | Easy | "LEVEL n" from the current level (ajeloyan) |
| 19 | Pac-gums on the board, by percentage of free cells | jbordelli | Done | Medium | `game/pellets.py`, seeded, `pacgum` in config |
| 20 | Win the level when all pac-gums are eaten | ajeloyan | Done | Easy | goes to the next level; the victory screen comes after the last one |
| 21 | HUD: score, lives, time left | to confirm | To do | Easy | uses the bitmap font |
| 22 | Decide what happens when the timer runs out | to confirm | To do | Easy | subject leaves it open |
| 52 | Fit the maze to the window: largest cell, centered below the HUD | ajeloyan | Done | Easy | `ui/layout.py` (`maze_layout`); works for every size the config accepts (15 to 101) |
| 53 | Handle maze generator failure | ajeloyan | Done | Easy | `MazeError` in `maze.py`, clear message in `pac-man.py`, no traceback |
| 55 | Window size defined once, passed to the game screen | ajeloyan | Done | Easy | `WINDOW_WIDTH`, `WINDOW_HEIGHT` in `ui/app.py`; the menus do not scale with the window yet |

### Phase 5 — Player

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 23 | Player movement and wall collisions | ajeloyan | Done | Medium | `game/player.py`: `Direction`, `can_move` (wall check), `start_cell` (free cell closest to the middle), `Player` with `update`/`step`; Pac-Man drawn and steered with arrows or WASD, cell by cell |
| 24 | Smooth movement (interpolation between cells) | ajeloyan | Done | Hard | drawn between cells with `direction` and `progress` |
| 25 | Death, lost life, respawn | to confirm | To do | Medium | |

### Phase 6 — Ghosts

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 26 | Ghost AI: Blinky to Pac-Man, Pinky four cells ahead, Inky mirrors Blinky through the pivot, Clyde shy near Pac-Man | jbordelli | Done | Hard | `game/ghost.py` (abstract `Ghost`, four subclasses), `game/pathfinding.py`; Clyde's rule to confirm |
| 27 | Draw ghosts, with chase, frightened and eaten modes | jbordelli | Done | Medium | ghosts drawn in `game.py` (jbordelli): blue sprite when frightened, hidden when eaten |
| 28 | Collisions between player and ghosts | both | Done | Medium | `touches()` in `game/ghost.py` and `game/collision.py`; `lose_life()` when a chasing ghost touches Pac-Man |
| 29 | BFS pathing around walls | jbordelli | Done | Hard | `first_step` in `game/pathfinding.py`: shortest path, reverse avoided unless it is a dead end |
| 57 | Ghosts start in the four corners | jbordelli | Done | Easy | `corner_spawn_cells`: Blinky top-left, Pinky top-right, Inky bottom-left, Clyde bottom-right; nearest free cell if a corner is the pillar |
| 58 | Ghosts never stop | jbordelli | Done | Easy | on their target, `keep_moving` takes the open neighbour nearest the target |
| 59 | Ghosts circle Pac-Man when he stays still | jbordelli | Replaced | Medium | orbit removed; every ghost within 3 cells (`CLOSE_RANGE`) goes straight for Pac-Man; ghosts may share a cell (`wait_on_shared_cells` removed: it could block them for good) |
| 60 | Ghost modes: chase, frightened, eaten | jbordelli | Done | Medium | frightened 6 s at half speed, fleeing to the farthest corner; eaten ghost hidden 10 s on its corner, then chasing again |

### Phase 7 — Score and highscores

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 30 | Score: pac-gum, super pac-gum, ghost | ajeloyan | In progress | Easy | pac-gum and super pac-gum done, points from the config; ghost points done: `points_per_ghost` for each frightened ghost eaten |
| 31 | Save and load highscores as JSON, robust to file errors | ajeloyan | Done | Medium | `game/highscores.py`; a file that is not a highscore file is never overwritten; scores capped at 9 999 999 |
| 32 | Name entry: 10 characters max, alphanumeric and spaces | ajeloyan | Done | Medium | `ui/screens/end_screen.py` |

### Phase 8 — Game flow

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 33 | Next level keeps score and lives, with a new seed each level | ajeloyan | Done | Medium | `load_level(index)` and `next_level()` in `game.py`: level 0 uses the config seed, the next ones a random seed; score and lives kept, timer restarted |
| 34 | Game over and win screens | ajeloyan | In progress | Medium | victory wired (`App.end_game`); game over to wire when lives are lost |
| 35 | Pause menu: resume or back to menu | ajeloyan | Done | Easy | `ui/screens/pause.py`: Resume and Main Menu over the frozen game; P or Escape opens and closes it |
| 36 | At least 10 levels, all the same size | both | Done | Easy | the 10 levels are played in a row; fewer than 10 in the config are completed by the parser |
| 37 | Cheat mode: invincibility, level skip, ghost freeze, extra lives, speed | jbordelli | Done | Medium | `game/cheats.py`; F1 invincible, F2 ghosts frozen, F3 timer frozen, F4 Pac-Man twice as fast, F5 next level; keys shown on the instructions screen (ajeloyan); no extra lives cheat (team choice) |

### Phase 9 — Quality

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 38 | pytest tests on the game logic | both | To do | Medium | |
| 39 | flake8 and mypy pass | both | In progress | Easy | passes on 2026-12-04 after the fixes; run `make lint` before each push |
| 56 | Edge case audit of the config and highscore files | ajeloyan | Done | Medium | see the 2026-12-04 session; to reuse for the acceptance test plan (#43) |
| 40 | Makefile: install, run, debug, clean, lint | to confirm | To check | Easy | |
| 41 | Complete `.gitignore` | to confirm | In progress | Easy | `dist/`, `build/`, `*.egg-info/` still missing |

### Phase 10 — Documentation and delivery

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 42 | README: sections required by the subject, AI usage declared | both | In progress | Medium | draft on 2026-12-05 |
| 43 | Acceptance test plan: features tested, bugs found and fixed | both | To do | Medium | |
| 44 | Packaging script or spec at repo root, unlisted build on Itch.io or Steam | both | To do | Hard | needs a working game first |
| 45 | In-package instructions: controls, options, configuration | both | To do | Easy | |

### Phase 11 — Cleanup (added 2026-12-02)

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 46 | Remove the empty stray file `e1.txt` | jbordelli | Done | Easy | output of a Ctrl+C test from the 2026-12-01 session, committed by mistake |
| 47 | Merge `canvas.py` and `font.py` into `ui/draw.py` | both | To do | Easy | update imports in `decor.py`, `main_menu.py` |
| 48 | No `transform.scale` for sprites | ajeloyan | Done | Medium | `scale_image` and `resize_image` in `decor.py` copy pixel by pixel (`get_at`/`set_at`); `resize_image` fits game sprites to the cell size |
| 49 | One set of colour constants in `decor.py` | both | To do | Easy | yellow, white and grey are repeated in four screens |
| 50 | Merge `maze.py` into `game/board.py` | jbordelli | Done (not pushed) | Easy | |
| 51 | Use `DOT_COLOR` from `decor.py` for pac-gums | jbordelli | To do | Easy | |
| 54 | Remove `src/game/game.py`, a copy of the game screen inside `game/` | ajeloyan | Done | Easy | imported pygame and failed with `ImportError` when imported |

## Decisions

| Date | Decision | Why |
|------|----------|-----|
| (to fill in) | No `logging` module; warnings printed with `print(..., file=sys.stderr)` | project requirement |
| (to fill in) | Identifiers and code in English | project language |
| (to fill in) | Text drawn with our own bitmap font, not `pygame.font` | MLX rule: `pygame.font` produces a surface that MLX has no equivalent for. No evaluator contact to confirm, so we keep the conservative choice. |
| (to fill in) | `pacgum` is a percentage of free non-corner cells | the subject gives no meaning for `pacgum: 42` |
| (to fill in) | Super pac-gums in the four corners, outside the percentage | the subject places them in the corners |
| (to fill in) | No pac-gum on the start cell | the player should not start on a pellet |
| (to fill in) | One level size in `config.json`, used for all 10 levels | simpler display; the same cell size everywhere |
| (to fill in) | Maze wrapper and start cell in `game/board.py` | both describe the board |
| (to fill in) | Screens go through the existing `App` and `Screen.update(dt)` loop | one loop for the whole app |
| (to fill in) | Pac-Man frames read from `pacman-<direction>/` (1, 2, 3) | assets provided by the team |
| 2026-12-02 | Shared screen style: frame, title with shadow, grey key hint at the bottom (`ui/decor.py`) | one look for all screens; the static part is drawn once on a surface, then copied each frame |
| 2026-12-04 | Same maze size for every level; difficulty grows with Pac-Man and ghost speed | the subject asks for at least 10 levels (first one seed 42, then random) but not for growing sizes |
| 2026-12-04 | Maze cell size computed from the window size, no maximum, maze centered | the configuration can be changed during the defense: any level size from 15 to 101 must still fit |
| 2026-12-04 | Check the generator output and raise `MazeError` on failure | the subject asks to handle generator failure; the package is reinstalled during the review |
| 2026-12-04 | The highscore file is written only if it is missing or holds a JSON list | a `highscore_filename` pointing to the config or a source file must not destroy it |
| 2026-12-04 | Fixed window size (800 x 600), not in the configuration | the maze adapts to the level size; to state in the README |
| 2026-12-04 | Seed starts at 1 | the generator treats 0 as "random", so the first level would change at each launch |
| 2026-12-04 | ajeloyan writes the player movement | avoid two versions of the player |
| 2026-12-05 | Ghost logic in `game/ghost.py` as an abstract `Ghost` base class; `player.py` left unchanged | Pac-Man's movement already works and belongs to ajeloyan |
| 2026-12-05 | Ghosts have their own copy of the movement loop, the same as Pac-Man's | keeps Pac-Man untouched; a shared base can come later if both agree |
| 2026-12-05 | Pinky aims four cells ahead of Pac-Man in the direction of his last move (`pacman_facing`) | same as the original game; the target stays when a wall blocks Pac-Man |
| 2026-12-05 | Pac-Man is still when `direction` is `None`; the ghosts then circle him, one of four cells 4 away per second | ghosts keep moving instead of waiting on their target |
| 2026-12-05 | Blinky never circles: he goes straight for Pac-Man | otherwise a player who stays still could never be caught |
| 2026-12-05 | Clyde chases Pac-Man beyond 8 cells, and goes to the bottom-left corner when closer | rule of the original game; to confirm with the team |
| 2026-12-05 | Ghosts start in the four corners, no ghost house yet | the ghost house is not written; corners are a first rule |
| 2026-12-05 | Ghosts never reverse unless they are in a dead end | same as the original game |
| 2026-12-05 | `GhostMode` with CHASE, FRIGHTENED and EATEN; only CHASE is dangerous | one rule for collisions: a frightened or eaten ghost does not cost a life |
| 2026-12-05 | Collision measured on the path of the frame, with `CATCH_DISTANCE` = 0.5 cell | a long frame could otherwise skip a crossing in a corridor |
| 2026-12-08 | Super pac-gum: all ghosts frightened for 6 s (`FRIGHTENED_TIME`), at half speed, fleeing to the farthest corner | simple escape rule; the durations are constants for now |
| 2026-12-08 | Eaten ghost hidden for 10 s on its start corner (`EATEN_TIME`), then chasing again; worth `points_per_ghost` | replaces the run back home, which let eaten ghosts catch Pac-Man again quickly |
| Open | Durations of frightened and eaten modes as config keys | constants in `ghost.py`; needs a change in `parsing.py` |
| Open | Super pac-gums sit in the corners where the ghosts start | a ghost still in its corner when Pac-Man arrives: eaten if frightened, lost life if chasing; to check with the team |
| 2026-12-10 | P and Escape both open and close the pause; Main Menu in the pause leaves the game | P sits next to WASD, Escape is the usual key; leaving the game is a choice in the pause, not a key |

## Blocked and solved

- `uv sync` failed with "Expected a Python module at src/pacman/__init__.py". Fixed with `[tool.uv] package = false`.
- "Distribution not found at vendor/…": the wheel path did not match the file at the root. Fixed.
- `ImportError: attempted relative import with no known parent package` when the code was pasted into `pac-man.py`. The launcher now only calls `main()`.
- Unknown keys in `config.json` were ignored silently. Added a check.
- `TypeError` on `Ghost(... kind=...)`: the `kind` field was missing. Added.
- Outer walls clipped by the window edge. Added a 4-pixel margin.
- Jerky movement. Fixed with interpolation and held-key tracking, in an earlier version that is not on GitHub.
- `Start Game` did nothing: `State.PLAYING` was not registered in `App`. Added.
- Pellets used `maze[x][y]` instead of `maze[y][x]`, which would fail on non-square mazes. Fixed.
- Config key mismatch: `levels` in `config.json` and `config["level"]` in code. Fixed.
- Syntax error in `game.py` (`;` instead of `,`, and a typo in `config`). Fixed.
- `git push` refused: password authentication is no longer supported by GitHub. Fixed with an SSH key.
- `git push` refused as non-fast-forward: the remote had two newer commits. Fixed with `git pull --rebase`, after committing local changes first.
- Conflict risk on `src/ui/app.py`: both sides changed the clock. Resolved by keeping `time.monotonic` and the `GameScreen` entry.
- `make lint` failed after the 2026-12-02 and 2026-12-04 pushes (missing final newlines, long lines, bad indentation in `app.py`, mypy `no-any-return` in `maze.py`). Fixed on 2026-12-04.
- The maze was capped at 24 px per cell and stuck to the top-left corner, using about 510 x 370 px of the 800 x 600 window. Replaced by `maze_layout`: 36 px cells, centered.
- The game screen had its own window size, unrelated to the real window: changing it misplaced the maze. The size is now set in `App` and passed to `GameScreen`.
- Setting `highscore_filename` to the config file's own name overwrote the config with the scores. Fixed with `can_save` in `Highscores`.
- Tracebacks on a config with very deep JSON nesting or a 5000-digit number, and the game failing to start with the same content in the highscore file or a null byte in its name. Fixed by catching `ValueError` and `RecursionError`.
- The game failed to start when launched from another folder: the menu sprite path was relative to the current folder. Now built from `__file__`.
- Ghosts stopped on their target: `first_step` returns `None` when start equals goal, so they stood still in play. Fixed by `keep_moving`, which takes the nearest open neighbour.
- With Pac-Man stuck against a wall, the ghosts went to his four-cell target and stayed there. Fixed by circling him while he is still.
- Two competing versions of the ghost base were written (an `Entity` base, then a `Ghost` base). The workspace was reset to `origin/main` and the unpublished files were deleted. Lesson: check `git status` and `origin/main` before writing code on top of an earlier session.
- `git diff` does not show untracked files: a new file needs `git add -N` to appear.
- `make lint` fails on `origin/main` because of two long lines in `game.py` (display code, not ghost code).
- Frightened ghosts kept their normal sprite: the render used `ghost.kind`. Fixed by choosing the sprite from the mode.
- `frighten()` parameter misspelt (`durantion`): the first super pac-gum would raise `NameError`. Fixed.

## Session log

Entries are most recent at the bottom. Dates to be filled in for early sessions.

### (to fill in) — Shared understanding and task split
- Who: jbordelli, ajeloyan
- Done: read the subject together, shared our understanding, split the tasks.
- Next step: start the individual tasks.

### (to fill in) — Configuration parsing
- Who: jbordelli
- Done: `config.json` parsing, bounds checks, warnings for non-conforming values.
- Tested: valid config loads without warnings; wrong values are reported without crashing.

### (to fill in) — Project setup and mazegenerator integration
- Who: (to confirm)
- Done: venv with `uv`, `pyproject.toml`, `Makefile`, `.gitignore`, wheel declared with `[tool.uv.sources]`.
- Tested: `uv sync` passes.

### (to fill in) — Application window, menu, highscores, end screens
- Who: ajeloyan
- Done: window, main menu, instructions, highscores screen, end screens with name entry, highscore file handling. On GitHub.

### (to fill in) — Maze and pac-gums on the game screen
- Who: jbordelli
- Done: maze generated from the configuration and drawn once per level. Pac-gums placed by percentage, super pac-gums in the corners. Not pushed.
- Tested: maze and pac-gums visible for the first level.

### 2026-12-01 — Git and wiring
- Who: jbordelli
- Done: fixed the push problems (see Blocked and solved). Connected the game screen to `App` so that `Start Game` opens it.
- Tested: `make run`, menu, instructions and highscores screens.

### 2026-12-02 — Player and cleanup plan
- Who: jbordelli
- Done: player logic (`game/player.py`), sprite loading (`ui/sprites.py`), movement with arrows or WASD. Merged `maze.py` into `game/board.py`. Reviewed the repository and listed duplicates (see roadmap, phase 11).
- Tested: (to confirm)

### 2026-12-04 — Single level size
- Who: jbordelli
- Done: one level entry in `config.json`, used for all 10 levels in `parsing.py`.
- Tested: (to confirm)

### 2026-12-02 — Screen design
- Who: ajeloyan
- Done: `ui/decor.py` with `draw_centered`, `draw_title` (title with a dark shadow), `draw_frame` (thick frame and thin inner line), `draw_dots` and `scale_image` (enlarge a sprite pixel by pixel, no `pygame.transform`). Main menu redrawn: big title, row of dots, smaller grey options, selected option in yellow with the player sprite as a cursor, key hint at the bottom. Instructions, highscores and end screens use the same frame, title and hint. On the end screen, the name being typed is bigger and yellow.
- Decided: the frame, title and hint of the menu are drawn once on a background surface, then copied each frame; only the options and cursor are redrawn.
- Blocked / solution: the bottom hint overlapped the last line of the instructions screen, because the old "Press Escape" line was still in the list. Removed from the list.
- Tested: `make lint`; every screen rendered to an image and checked (full and empty highscore table, victory, game over, score not in the top 10). Menu frame drawn in about 2 ms.

### 2026-12-04 — Fixes after the merge, maze fitted to the window
- Who: ajeloyan
- Done: fixed the lint errors left on GitHub; removed `src/game/game.py`; `make_maze` now checks the generator output and raises `MazeError`, caught in `pac-man.py`; new `ui/layout.py` with `maze_layout` (largest whole cell size that fits, maze centered below the HUD); the game screen uses it instead of `fit_cell_size` and `MAX_CELL_SIZE`.
- Decided: see the 2026-12-04 decisions (same size for every level, speed changes instead; no maximum cell size).
- Tested: `make lint` passes. Generator failure simulated (exception and wrong grid): clear "Maze error" message, exit code 1, no traceback. Generator checked from 15 x 15 to 101 x 101. `maze_layout` checked for 21 x 15, 15 x 15, 31 x 25, 101 x 101, 101 x 15 and a 1280 x 960 window. Game screen rendered: 36 px cells, maze centered, last east and south walls drawn, pac-gums centered in their cells.
- Next step: pass the real window size to the game screen; player movement, once the owner and the unpushed `game/player.py` are sorted out.

### 2026-12-04 — Window size, highscore file protection, edge case audit
- Who: ajeloyan
- Done: window size defined once in `App` and passed to the game screen; the highscore file is only written when it is missing or holds a JSON list (`can_save`); fixes from the audit: `ValueError` and `RecursionError` caught when reading the config and the highscores, sprite path built from `__file__`, scores capped at 9 999 999, seed minimum set to 1, default highscore file name aligned with the config and `.gitignore` (`highscore.json`).
- Decided: see the 2026-12-04 decisions (fixed window size, highscore file protection, seed from 1, player movement owner).
- Tested: `make lint` passes. App run at 800 x 600 and 1200 x 800 with keyboard navigation through every screen. Highscore protection checked on the config itself, a `.py` file, broken JSON, a folder, a valid file, a missing file and `save()` without `load()`, and through the full game with a config naming itself as the highscore file: the config stays unchanged. `pac-man.py` run on 42 trapped configs (empty, binary, BOM, wrong types, out-of-range values, odd levels, odd highscore file names) and 5 trapped highscore files, and launched from another folder: no traceback, the game starts in every case.
- Next step: player movement.

### 2026-12-05 — Player logic, first part
- Who: ajeloyan
- Done: `game/player.py` without pygame: `Direction` (four moves as (dx, dy)), `can_move` (wall bit of the cell, plus a grid bounds check), `start_cell` (free cell closest to the middle, since the middle can be in the 42 pillar), `Player` (cell and direction).
- Tested: `make lint` passes. On 108 mazes (sizes from 15 to 101, seeds 1, 42 and 777): the start cell is never in the pillar, walls block both ways, no move enters the pillar, every free cell can be reached from the start cell.
- Next step: draw Pac-Man on its start cell, with no pac-gum under it.

### 2026-12-05 — Sprites ready for the maze
- Who: ajeloyan
- Done: renamed `pacman-left/2 .png` and `3 .png` (a space before the dot would have made loading fail); added `resize_image` in `ui/decor.py`, which resizes an image to any square size pixel by pixel, smaller or bigger, so the 16 x 16 sprites fit cells from 5 px (101 x 101 maze) to 36 px and more.
- Tested: `make lint` passes. Sizes 1, 5, 8, 16, 32, 36 and 48: right size, transparency kept; size 16 gives the same image; size 48 gives the same result as `scale_image` with factor 3.
- Next step: show Pac-Man on the game screen.

### 2026-12-05 — Pac-Man on the game screen
- Who: ajeloyan
- Done: the game screen creates the `Player` on `start_cell`, passes that cell to `create_pellets` so no pac-gum is under Pac-Man, loads `pacman-right/2.png` once resized to the cell size, and draws it on its cell.
- Tested: `make lint` passes; `make run` shows Pac-Man in the middle. Rendered with 21 x 15 (36 px cells), 15 x 15 (36 px) and 101 x 101 (5 px): Pac-Man fits his cell, no pac-gum under him.
- Next step: keyboard and cell-by-cell movement.

### 2026-12-05 — Player movement logic
- Who: ajeloyan
- Done: `Player` gets `wanted` (last direction asked, kept until it can be taken), `progress` and `speed` (cells per second, 6 by default, `PLAYER_SPEED`); `update(dt, maze)` adds up the time and calls `step` for each whole cell; `step` turns to `wanted` when open, goes on straight otherwise, and stops in front of a wall.
- Decided: speed is stored in each player, so the level and the cheat mode can change it; Pac-Man and ghost speeds will grow with the level (to settle when level progression is done).
- Tested: `make lint` passes. 5000 frames of random keys on 21 x 15, 15 x 15 and 101 x 101: never through a wall or into the pillar. Stops at walls; a turn asked before a crossing is done at the crossing; half-turn on the next step; a key toward a wall while still does nothing; 6 cells per second (the 6th step can land one frame late because of float rounding, without drift).
- Next step: keyboard (arrows and WASD) and `update` on the game screen.

### 2026-12-05 — Pac-Man moves on screen
- Who: ajeloyan
- Done: `KEY_DIRECTIONS` in the game screen (arrows and WASD; ZQSD on AZERTY, since `event.key` is the physical key); `handle_event` sets `player.wanted`; `GameScreen.update` calls `player.update`.
- Tested: `make lint` passes; `make run`: Pac-Man moves cell by cell, stops at walls, turns at crossings. Simulated key presses in the app: blocked keys do nothing, up and down move him, Escape returns to the menu.
- Next step: eat the pac-gums and count the score.

### 2026-12-05 — Eating pac-gums, score
- Who: ajeloyan
- Done: the game screen calls `Pellets.eat` on Pac-Man's cell after each move and adds `points_per_pacgum` or `points_per_super_pacgum` from the configuration; `SCORE` shown at the top right.
- Tested: `make lint` passes. Two minutes of simulated random play: 54 of 127 pellets eaten (53 pac-gums, 1 super), score 580 = 53 x 10 + 50, eaten pellets no longer drawn.
- Next step: smooth movement between cells, sprite facing the direction, restart the game when Start Game is chosen again.

### 2026-12-05 — Pac-Man faces his direction and chews
- Who: ajeloyan
- Done: `load_pacman_sprites` loads the 3 frames of the 4 directions, resized to the cell once; the game screen keeps `facing` (last direction moved, so Pac-Man does not turn back right when a wall stops him) and `mouth_time`; the frames are played back and forth (open, half, closed, half) at 12 per second while he moves.
- Blocked and solved: Pac-Man did not turn, because of a typo (`self.facting`): Python creates the misspelt attribute without any error, and mypy does not catch it either.
- Tested: `make lint` passes; `make run`. Simulated: faces right at the start, up then down after the keys, all 4 mouth steps played, mouth frozen and facing kept when stopped by a wall.
- Next step: start a new game each time Start Game is chosen.

### 2026-12-05 — New game at each Start Game
- Who: ajeloyan
- Done: `GameScreen.start()` resets Pac-Man, the pac-gums, the score, the facing and the mouth animation; `__init__` keeps only what does not change (maze, its surface, sprites, points) and calls `start()`. `App` keeps the game screen in `self.game` (typed `GameScreen`, so mypy knows `start`) and calls `start()` only when going from the menu to the game, so that coming back from the pause will not restart.
- Tested: `make lint` passes. Simulated: after some play (score 30, 3 pac-gums eaten), Escape then Start Game gives score 0, Pac-Man back in the middle facing right, 127 / 127 pac-gums. The maze is the same, as the subject asks for the first level (fixed seed).
- Next step: win the level when every pac-gum is eaten, and show the victory screen.

### 2026-12-05 — Victory when every pac-gum is eaten
- Who: ajeloyan
- Done: `GameScreen` sets `result` to `State.VICTORY` when `Pellets.is_empty()`; `App.update` sees it and calls `end_game`, which gives the score to the end screen (`EndScreen.start`) then switches to it. `App` keeps both end screens in attributes (`self.victory`, `self.game_over`) so mypy knows `start`. The same path will serve the game over.
- Blocked and solved: after a win, Start Game went straight back to the victory screen with a score of 0, because `result` was reset in `__init__` and not in `start()`. Rule kept: everything that changes during a game is reset in `start()`.
- Tested: `make lint` passes. Two full games played by a simulated player through the real keys and loop: victory after 51 s with 1430 points (123 x 10 + 4 x 50), name entered and saved to the highscore file, new game starts normally, second victory.
- Next step: smooth movement between cells.

### 2026-12-05 — Smooth movement
- Who: ajeloyan
- Done: `Player.step` now arrives at the next cell, then `choose_direction` picks the next move at once (wanted if open, else straight on, else stop). While moving, `direction` and `progress` say where Pac-Man is between two cells, and the game screen draws him there. Standing still, a key press starts him on the next frame; stopped by a wall, he is drawn at the centre of his cell.
- Tested: `make lint` passes; `make run`. 6000 frames of random keys on 21 x 15, 15 x 15 and 101 x 101: `direction` is always open (never drawn into a wall), no move through a wall or into the pillar, at most 0.1 cell per frame at 6 cells per second (no jump); starts on the first frame after a key; stops centred at a wall.
- Next step: ghosts, lives, HUD, timer, levels, pause (to split with jbordelli).

### 2026-12-05 — README draft, docstrings everywhere
- Who: ajeloyan
- Done: README draft with every section the subject asks for (description and status, instructions, configuration, highscore, maze generation, implementation, architecture, project management, resources and use of AI). Docstrings added where they were missing: `parsing.py` (module and every function), `pellets.py` (`eat`, `create_pellets`), `canvas.py`, `pac-man.py`, and the four package `__init__.py`. Every module, class and function now has one.
- Review of `parsing.py`, points to fix: missing keys are replaced by defaults without a message (the subject asks for clear messages on missing keys); a non-UTF-8 file is reported as "invalid JSON" because the `ValueError` branch catches `UnicodeDecodeError` first; with 2 to 9 levels, the padding uses 21 x 15 levels instead of the size given in the file.
- Next step: fix those points, move the logbook to a project management folder, check the AI section of the README with jbordelli.

### 2026-12-05 — Configuration fixes
- Who: ajeloyan (with the assistant, on jbordelli's `parsing.py`)
- Done: a missing key, in the file or in a level, now gives a warning before taking its default; a file that is not UTF-8 is reported as unreadable instead of invalid JSON (the `OSError`/`UnicodeDecodeError` branch now comes first); with 2 to 9 levels the last level is repeated up to 10 instead of adding 21 x 15 levels; with no valid level, the default levels are used with a warning. README configuration section updated to match.
- Tested: `make lint` passes; `config.json` loads without warnings; partial config, two levels, empty and garbage level lists, binary file give the expected warnings and values; the 42 trapped configs of the audit still start the game with no traceback.
- Next step: move the logbook to a project management folder, check the AI section of the README with jbordelli.

### 2026-12-05 — Ghost movement, greedy version
- Who: jbordelli (with the assistant)
- Done: ghosts move cell by cell towards a target, taking the closest open neighbour.
- Tested: two of four fixed targets never reached (the greedy choice loops).
- Next step: shortest path.

### 2026-12-05 — Shared base attempt (reverted)
- Who: jbordelli (with the assistant)
- Done: tried one movement base for Pac-Man and the ghosts.
- Decided: Pac-Man's movement stays as ajeloyan wrote it; the ghosts get their own base.
- Blocked and solved: local work out of sync with GitHub; reset to `origin/main`, unpublished files removed.

### 2026-12-05 — Shortest path and targets
- Who: jbordelli (with the assistant)
- Done: `game/pathfinding.py` (BFS, `nearest_free`, `ahead`); `game/ghost.py` with Blinky, Pinky, Inky and Clyde and their targets.
- Decided: Pinky uses Pac-Man's last move direction; Clyde's rule to confirm with the team.
- Tested: 300 random cell pairs, the first move always shortens the path; each target checked.
- Next step: corner spawns, ghosts that never stop.

### 2026-12-05 — Display prototype (not pushed)
- Who: jbordelli (with the assistant)
- Done: ghosts shown in the local `game.py`, to check the logic on the maze.
- Decided: the display belongs to ajeloyan; not pushed.
- Tested: 10 seconds of game with four ghosts, no error.

### 2026-12-05 — Corners, no stopping, orbit
- Who: jbordelli (with the assistant)
- Done: ghosts start in the four corners and never stop; when Pac-Man is still, they circle him (Blinky excepted).
- Blocked and solved: ghosts froze on their target; fixed by taking the nearest open neighbour.
- Tested: 20 seconds with Pac-Man still, no ghost stopped.
- Next step: collisions.

### 2026-12-05 — Collision logic
- Who: jbordelli (with the assistant)
- Done: `game/collision.py`, `GhostMode`, `touches()` and `is_caught()` in `game/ghost.py`.
- Decided: contact is checked on the path of each frame; only CHASE is dangerous.
- Tested: head-on crossing, distant ghost, frightened and chasing ghost on contact.
- Next step: frightened and eaten behaviour; `lose_life()` call in the game screen (display).

### 2026-12-08 — Ghost modes and display
- Who: jbordelli (with the assistant)
- Done: ghosts drawn on the game screen; `lose_life()` on contact with a chasing ghost; super pac-gum makes the ghosts frightened (blue, half speed, fleeing to a corner) for 6 s; eaten ghosts hidden for 10 s on their corner, then chasing again; `points_per_ghost` for each frightened ghost eaten.
- Decided: see the 2026-12-08 decisions.
- Tested: headless: super pac-gum gives four frightened ghosts; back to chase after 6 s; eaten ghost hidden at 9 s, visible again at 11 s; score +200 and lives unchanged when a frightened ghost is eaten.
- Next step: decide what to push (`ghost.py`, `collision.py`, the display with ajeloyan); durations in config.

### 2026-12-10 — Review of the ghost integration
- Who: ajeloyan (with the assistant)
- Done: pulled jbordelli's ghost commits; docstrings completed (`GhostMode`, `eaten`, `GameScreen`, `respawn`, `update`, `render`).
- Tested (headless; `make lint` passes): 6000 frames with random moves on 21x15, 51x51 and 101x101 mazes, no error, lives lost on contact; frightened ghost on Pac-Man: +200, ghost hidden on its corner, back in chase after 10 s, back frightened if the frightened mode still runs; chasing ghost on Pac-Man: one life lost, ghosts back in their corners.
- Next step: level progression with growing speed (ajeloyan).

### 2026-12-10 — Levels: `load_level`
- Who: ajeloyan (with the assistant)
- Done: maze, layout, sprites, ghost corners, respawn and pac-gums moved from `__init__` into `load_level(index)`; `start()` resets score, lives and result, then calls `load_level(0)`.
- Decided: level 0 keeps the config seed, the next levels use `random.randint(1, 2**31 - 1)`; sprites are resized at each level because the levels of `config.json` may have different sizes.
- Blocked and solved: mypy "Too many arguments" on `randint(1, 2**31, - 1)` (extra comma).
- Tested (headless; `make lint` passes): `load_level` 0 to 9 builds each maze with four ghosts; `start()` gives the same first maze again.
- Next step: switch to the next level when the pac-gums are eaten; victory after the last level.

### 2026-12-10 — Levels: next level and HUD
- Who: ajeloyan (with the assistant)
- Done: `next_level()` called when the pac-gums are eaten: loads the next level, or sets `State.VICTORY` after the last one; HUD shows "LEVEL n".
- Tested (headless; `make lint` passes): the 10 levels in a row, 10 different mazes, score and lives kept, timer back to 90 s at each level, victory after level 10; Start Game again gives level 1 with the seed 42 maze.
- Next step: Pac-Man and ghost speed growing with the level.

### 2026-12-10 — Pause menu
- Who: ajeloyan (with the assistant)
- Done: `PauseScreen` in `ui/screens/pause.py`: the game drawn as it is, a black box with a blue border, "PAUSED", Resume and Main Menu; registered in `App` for `State.PAUSED`; P or Escape in the game opens it, P or Escape in it resumes.
- Decided: the box is drawn once (`fill_rect` is per pixel, too slow at each frame); the selection goes back to Resume when the pause is left. Pac-Man and ghost speed stays the same at every level: the subject does not ask for it.
- Blocked and solved: Escape still went to the menu: the change in `game.py` was missing.
- Tested (headless; `make lint` passes): P and Escape open the pause; 2 seconds of pause leave the timer, Pac-Man and the ghosts unchanged; resume goes on with the same game; Main Menu then Start Game gives a new game at level 1 with 90 s; render 2.4 ms per frame in pause.
- Next step: cheat mode.

### 2026-12-10 — Review of the cheats and the new ghost rules
- Who: ajeloyan (with the assistant)
- Done: pause rebased on jbordelli's cheat commits (one conflict in `handle_event`, kept both the pause keys and the cheat keys); review of `cheats.py`, F1 to F4 and `wait_on_shared_cells`.
- Tested (headless; `make lint` passes): F1 and F3 for 50 s: no life lost, timer stays at 90; F2 stops the ghosts; F4 nine times reaches level 10, once more gives the victory.
- Blocked: ghosts can block each other for good. Four ghosts meeting in a corridor each step onto a cell another one just took, all go back, and the same thing happens at every frame (seen for 24 s with F1 on; without F1 a lost life resets them). To fix in `wait_on_shared_cells` (jbordelli).
- Open: show the cheat keys in the instructions and the README, and which cheats are on in the HUD; extra lives and speed cheats; cheats stay on from one game to the next; a game finished with cheats can enter the highscores.

### 2026-12-10 — Cheat keys on screen, ghost blocking fixed
- Who: ajeloyan (with the assistant)
- Done: instructions screen: "P or Escape : pause" and the cheat keys (F1 to F5) in a small yellow block above the hint; `wait_on_shared_cells` removed from `game.py`.
- Decided: ghosts may share a cell; no extra lives cheat.
- Tested (headless; `make lint` passes): 6000 frames with and without F1, with Pac-Man moving and still: no ghost stays more than 0.3 s on one cell (24 s before the fix).
- Open: the README does not list the cheat keys yet; cheats stay on from one game to the next; a game played with cheats can enter the highscores.

## Open questions

- **`pacgum : 42`**: the subject does not define it. We use it as a percentage. Ask the evaluator if possible, and document the choice in the README.
- **"Pacgums in most corridors"**: with a percentage, not every corridor has a pac-gum. Confirm that this is acceptable.
- **Pause key**: P or Escape. Escape currently returns to the menu from the game screen.
- **`transform.scale`**: not used; `scale_image` in `decor.py` enlarges sprites pixel by pixel. To reuse for the player and ghost sprites.
- **Timer at zero**: lose a life and restart the level, or another rule.
- **Clyde's rule** (beyond 8 cells he chases, closer he goes to the bottom-left corner): to confirm with the team.
- **Ghost house**: not written yet. The corner spawns are a first rule.
- **Collision method**: compare decimal positions (`cell + direction × progress`), not only cells, so two ghosts crossing a corridor are caught too.
- **Orbit values**: no longer used, the orbit was removed.

## Notes

- AI assistance: Claude (Anthropic) was used to explain concepts.

## To do

See the roadmap above. Priorities for the next session:
1. Player movement and wall collisions (#23).
2. Wire the win and lose flow (#20, #34) so that the end screens are reached.
3. Score and HUD (#21, #30).
4. Ghost modes and display (#27, #28, #60): done and pushed by jbordelli.
5. Level progression with growing speed (ajeloyan, next).
