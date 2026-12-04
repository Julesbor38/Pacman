# Logbook — Pac-Man "Ghosts! More ghosts!"

## Team

- jbordelli
- ajeloyan

Task split, agreed at the start after both of us shared our understanding of the subject:

- jbordelli: `config.json` parsing, maze and pac-gums on the game screen, ghost AI
- ajeloyan: application window and interface, main menu, highscores and end screens, highscore saving
- Shared: project setup, structure, MLX constraint review, cleanup
- Player movement: planned for ajeloyan in the roadmap, but written by jbordelli with the assistant. Owner to confirm (#23).

## Status at a glance (2026-12-04)

- **On GitHub (`origin/main`, `bdb3189`)**: main menu, instructions screen, highscores screen, end screens with name entry, highscore file handling, the application loop with `update(dt)`.
- **Done locally, not pushed yet**: maze on the game screen, pac-gums placed by percentage, single level size for all 10 levels, board helpers, player movement, Pac-Man sprites, `Start Game` wiring.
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
| 13 | Check that every pygame call is MLX-equivalent | both | In progress | Medium | `scale_image` still uses `transform.scale` (#48) |

### Phase 3 — Menu

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 14 | Main menu: Start Game, View Highscores, Instructions, Exit | ajeloyan | Done | Medium | Start Game wired locally, not pushed |
| 15 | Instructions screen | ajeloyan | Done | Easy | |
| 16 | Highscores screen | ajeloyan | Done | Easy | |

### Phase 4 — Level

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 17 | Generate and display the maze | jbordelli | Done (not pushed) | Medium | `game/board.py`, `ui/screens/game.py` |
| 18 | Show the level number over the maze | jbordelli | Done (not pushed) | Easy | label is hard-coded to "LEVEL 1" |
| 19 | Pac-gums on the board, by percentage of free cells | jbordelli | Done (not pushed) | Medium | `game/pellets.py`, seeded, `pacgum` in config |
| 20 | Win the level when all pac-gums are eaten | to confirm | To do | Easy | `Pellets.is_empty()` exists, not used yet |
| 21 | HUD: score, lives, time left | to confirm | To do | Easy | uses the bitmap font |
| 22 | Decide what happens when the timer runs out | to confirm | To do | Easy | subject leaves it open |

### Phase 5 — Player

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 23 | Player movement and wall collisions | to confirm | Done (not pushed) | Medium | `game/player.py`, arrows or WASD |
| 24 | Smooth movement (interpolation between cells) | to confirm | To do | Hard | current version moves cell by cell |
| 25 | Death, lost life, respawn | to confirm | To do | Medium | |

### Phase 6 — Ghosts

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 26 | Ghost AI, four personalities | jbordelli | To check | Hard | logic written, not in the repository yet |
| 27 | Draw ghosts, with chase, frightened and eaten modes | jbordelli | To do | Medium | sprites in `ui/assets/ghosts/` |
| 28 | Collisions between player and ghosts | both | To do | Medium | |
| 29 | BFS pathing around walls | jbordelli | To do | Hard | optional, the limit is documented |

### Phase 7 — Score and highscores

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 30 | Score: pac-gum, super pac-gum, ghost | to confirm | To do | Easy | |
| 31 | Save and load highscores as JSON, robust to file errors | ajeloyan | Done | Medium | `game/highscores.py` |
| 32 | Name entry: 10 characters max, alphanumeric and spaces | ajeloyan | Done | Medium | `ui/screens/end_screen.py` |

### Phase 8 — Game flow

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 33 | Next level keeps score and lives, with a new seed each level | to confirm | To do | Medium | first level uses seed 42 |
| 34 | Game over and win screens | ajeloyan | In progress | Medium | screens done; the game must call `start(score)` |
| 35 | Pause menu: resume or back to menu | to confirm | To do | Easy | key to decide: P or Escape |
| 36 | At least 10 levels, all the same size | both | In progress | Easy | one entry in config, repeated 10 times (not pushed) |
| 37 | Cheat mode: invincibility, level skip, ghost freeze, extra lives, speed | both | To do | Medium | for peer review |

### Phase 9 — Quality

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 38 | pytest tests on the game logic | both | To do | Medium | |
| 39 | flake8 and mypy pass | both | In progress | Easy | passed on 2026-12-01, recheck after recent edits |
| 40 | Makefile: install, run, debug, clean, lint | to confirm | To check | Easy | |
| 41 | Complete `.gitignore` | to confirm | In progress | Easy | `dist/`, `build/`, `*.egg-info/` still missing |

### Phase 10 — Documentation and delivery

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 42 | README: sections required by the subject, AI usage declared | both | To do | Medium | |
| 43 | Acceptance test plan: features tested, bugs found and fixed | both | To do | Medium | |
| 44 | Packaging script or spec at repo root, unlisted build on Itch.io or Steam | both | To do | Hard | needs a working game first |
| 45 | In-package instructions: controls, options, configuration | both | To do | Easy | |

### Phase 11 — Cleanup (added 2026-12-02)

| # | Action | Owner | Status | Difficulty | Note |
|---|--------|-------|--------|------------|------|
| 46 | Remove the empty stray file `e1.txt` | both | To do | Easy | |
| 47 | Merge `canvas.py` and `font.py` into `ui/draw.py` | both | To do | Easy | update imports in `decor.py`, `main_menu.py` |
| 48 | Replace `transform.scale` in `scale_image` with an MLX-equivalent | ajeloyan | To do | Medium | used for the menu cursor |
| 49 | One set of colour constants in `decor.py` | both | To do | Easy | yellow, white and grey are repeated in four screens |
| 50 | Merge `maze.py` into `game/board.py` | jbordelli | Done (not pushed) | Easy | |
| 51 | Use `DOT_COLOR` from `decor.py` for pac-gums | jbordelli | To do | Easy | |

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
| Open | Pause key: P or Escape | the instructions say Escape, but Escape returns to the menu in the game screen |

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

## Open questions

- **`pacgum : 42`**: the subject does not define it. We use it as a percentage. Ask the evaluator if possible, and document the choice in the README.
- **"Pacgums in most corridors"**: with a percentage, not every corridor has a pac-gum. Confirm that this is acceptable.
- **Pause key**: P or Escape. Escape currently returns to the menu from the game screen.
- **Player movement owner**: ajeloyan (roadmap) or jbordelli (written). Avoid two versions of the player.
- **`transform.scale`**: replace it with an MLX-equivalent, or use sprites already at the right size.
- **Timer at zero**: lose a life and restart the level, or another rule.

## Notes

- AI assistance: Claude (Anthropic) was used to explain concepts and draft parts of the code. This must be declared in the README, as the subject requires.

## To do

See the roadmap above. Priorities for the next session:
1. Push the local work (maze, pac-gums, player, board, config) after checking it runs with `make run`.
2. Wire the win and lose flow (#20, #34) so that the end screens are reached.
3. Score and HUD (#21, #30).
4. Ghosts on the screen (#27, #28).