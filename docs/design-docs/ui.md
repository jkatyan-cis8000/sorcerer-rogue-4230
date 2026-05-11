# UI Rendering

## Overview
The `ui.py` module provides text-based rendering for the 80x80 game grid and UI elements.

## Implementation

### `clear_screen() -> None`
- Clears the terminal screen using `curses.clear()`

### `render_map(grid, entities) -> None`
- Draws the game state on 80x80 grid
- Renders grid tiles from the map data
- Renders entities:
  - Player: `@`
  - Monster: `M`
  - Other: `?`

### `render_ui(player) -> None`
- Displays player stats in top-left corner
- Shows HP and current level

## Rendering Constraints
- Grid is fixed at 80x80 (`GRID_SIZE`)
- Uses curses for terminal rendering
- Entities are drawn after grid tiles
