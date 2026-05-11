# Input Handling

## Overview
The `input.py` module provides keyboard input handling for WASD movement and commands.

## Implementation

### `get_direction() -> Direction | None`
- Returns movement vector based on WASD keys
- Returns `None` if no valid key pressed
- Uses `KEY_MAPPING` from config for key-to-vector translation

### `handle_input() -> str | None`
- Returns command strings for game actions:
  - `'move_up'`, `'move_down'`, `'move_left'`, `'move_right'`
  - `'quit'` for exit command
- Returns `None` if no valid input

## Integration
- Uses `curses.getch()` for non-blocking input
- Integrates with `config.KEY_MAPPING` for consistent key handling
