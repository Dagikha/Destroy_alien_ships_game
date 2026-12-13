# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A Pygame "Alien Invasion" game in an early stage: a ship moves left/right over a background that cycles between day and night. `bullet.py` exists but is empty (bullets are the next feature). There is no test suite, linter config, dependency file, or git repo.

## Running

```bash
pip install pygame
python Alien_Invasion.py
```

Run from the repository root: `ship.py` loads `images/ship.bmp` via a relative path, so launching from another directory fails. `Alien_Invasion.py` calls `run_game()` at module level (no `if __name__ == "__main__"` guard), so importing it starts the game.

## Architecture

The structure is procedural and passes shared objects explicitly rather than using a central game class:

- `Alien_Invasion.py` — entry point. Calls `pygame.init()`, builds the `Settings` instance (conventionally named `ai_settings`) and the screen, creates game objects, then runs the main loop: `gf.check_events(ship)` → `ship.update()` → `gf.update_screen(ai_settings, screen, ship)`.
- `game_functions.py` (imported as `gf`) — stateless functions for event handling and rendering. `check_events` dispatches to `check_keydown_events` / `check_keyup_events`. When adding new game objects (bullets, aliens), extend these functions' signatures and the calls in the main loop.
- `settings.py` — single `Settings` class holding all tunables (screen size, colors, speeds, day/night timing). New constants belong here and are read through the `ai_settings` reference that objects receive in their constructors.
- `ship.py` — `Ship` sprite. Movement is flag-driven: KEYDOWN/KEYUP set `moving_left`/`moving_right`, and `update()` applies `ship_speed_factor` each frame, stopping at the screen edges. Horizontal position is tracked in the float `self.center` and copied to the integer `rect.centerx`, so fractional speeds work. `moving_up`/`moving_down` flags exist in `update()` but no keys set them yet.

### Day/night background

The background color is not static: `update_screen` calls `gf.get_bg_color(ai_settings)` every frame, which derives the color from `pygame.time.get_ticks()`. The game starts in day, switches every `day_night_interval` ms, and linearly fades over `day_night_transition` ms at the start of each phase. `update_screen` writes the result back into `ai_settings.bg_color`, so `bg_color` in `Settings` is only the initial value.

### Object pattern

Game objects follow the pattern `__init__(ai_settings, screen)`, `update()` for state changes, and `blitme()` for drawing, called from `update_screen` after the background fill and before `pygame.display.flip()`.
