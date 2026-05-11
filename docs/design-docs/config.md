# Configuration Module

## Overview

The `config.py` module provides centralized configuration constants for the roguelike game. This ensures all parts of the game use consistent values for game rules and mechanics.

## Constants

### Grid Dimensions
- `GRID_SIZE = 80` - Defines the 80x80 game map dimensions

### Player Statistics
- `PLAYER_START_HP = 100` - Initial health points for the player character

### Healing Mechanics
- `HP_RESTORATION_MIN = 20` - Minimum health restored by treasure chests
- `HP_RESTORATION_MAX = 30` - Maximum health restored by treasure chests

### Movement
- `MOVEMENT_COST = 1` - Action cost for each movement step

### Input Handling
- `KEY_MAPPING` - Dictionary mapping keyboard keys to movement directions:
  - WASD keys: `ord('w')`, `ord('a')`, `ord('s')`, `ord('d')`
  - Arrow keys: `curses.KEY_UP`, `curses.KEY_LEFT`, `curses.KEY_DOWN`, `curses.KEY_RIGHT`
  - Direction values are (x, y) coordinate deltas

## Design Decisions

1. **Centralized Configuration**: All game constants in one module for easy modification and consistency.

2. **Curses Integration**: Input mapping uses the curses library's key constants for cross-platform compatibility.

3. **Direction Representation**: Movement directions use (dx, dy) coordinate deltas for consistency with the Coords type.

## Usage

```python
from src.config import GRID_SIZE, PLAYER_START_HP, KEY_MAPPING

# Access grid size
size = GRID_SIZE  # 80

# Get movement for 'w' key
move = KEY_MAPPING[ord('w')]  # (0, -1)
```
