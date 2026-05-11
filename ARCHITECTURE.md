# ARCHITECTURE.md

Domain map and package structure for Tower of the Sorcerer-inspired roguelike.

## Overview

A turn-based roguelike game featuring:
- Fixed 80x80 grid map
- Player movement via W/A/S/D keys
- Monster combat (player HP - monster HP)
- Treasure chests restore 20-30 HP
- Door-based level progression
- Guaranteed valid path from start to door

## Module Structure

```
src/
├── main.py          # Entry point, game loop
├── config.py        # Constants (GRID_SIZE, HP values, etc.)
├── types.py         # Type definitions (Coords, Entity, etc.)
├── mapgen.py        # Procedural map generation with guaranteed path
├── entity.py        # Entity classes (Player, Monster, Chest, Door)
├── combat.py        # Combat logic and damage resolution
├── input.py         # Keyboard input handling (WASD)
├── ui.py            # Display and UI rendering
├── level.py         # Level state management
└── game.py          # Main game orchestration

docs/design-docs/
├── mapgen.md        # Map generation algorithm
├── pathfinding.md   # Path validation algorithm
└── combat.md        # Combat mechanics documentation
```

## Module Details

### config.py
**Responsibility:** Centralized configuration constants

**Exports:**
- `GRID_SIZE = 80` - Map dimensions
- `PLAYER_START_HP = 100` - Initial player HP
- `HP_RESTORATION_MIN = 20` - Minimum chest heal
- `HP_RESTORATION_MAX = 30` - Maximum chest heal
- `MOVEMENT_COST = 1` - Movement action cost
- `KEY_MAPPING` - WASD key bindings

### types.py
**Responsibility:** Core type definitions

**Exports:**
- `Coords = tuple[int, int]` - Grid coordinates
- `Direction = tuple[int, int]` - Movement vector
- `TileType = enum(WALL, FLOOR, DOOR)`
- `Entity = dataclass` - Base entity class
- `Player = dataclass extends Entity`
- `Monster = dataclass extends Entity`
- `Chest = dataclass extends Entity`
- `Door = dataclass extends Entity`

### mapgen.py
**Responsibility:** Procedural map generation with guaranteed path

**Exports:**
- `generate_map() -> tuple[list[list[TileType]], Coords, Coords]` - Returns grid, start pos, door pos
- `validate_path(grid, start, door) -> bool` - Verifies path exists
- `carve_path(grid, start, door) -> None` - Ensures connectivity

### entity.py
**Responsibility:** Entity classes and state management

**Exports:**
- `Player(name="player", hp=100, coords=(1,1))`
- `Monster(name, hp, damage, coords)`
- `Chest(coords)`
- `Door(coords)`

### combat.py
**Responsibility:** Combat resolution

**Exports:**
- `resolve_combat(player_hp, monster_damage) -> int` - Returns new HP
- `damage_entity(entity, amount) -> bool` - Returns True if dead

### input.py
**Responsibility:** Keyboard input handling

**Exports:**
- `get_direction() -> Direction | None` - Returns movement vector based on WASD
- `handle_input() -> str | None` - Returns command string

### ui.py
**Responsibility:** Display and UI rendering

**Exports:**
- `render_map(grid, entities) -> None` - Draws the game state
- `render_ui(player) -> None` - Draws HP and monster stats
- `clear_screen() -> None`

### level.py
**Responsibility:** Level state management

**Exports:**
- `Level(grid, start, door, monsters, chests)`
- `load_level(level_num) -> Level`
- `update_level_state(level, entities) -> Level`

### game.py
**Responsibility:** Main game orchestration

**Exports:**
- `Game(player, current_level)`
- `run_game_loop() -> None`
- `next_level() -> None`

## Module Interfaces

### mapgen ↔ entity relationship
- `mapgen.generate_map()` returns grid and coordinate pairs
- `game.py` converts coordinate pairs to entity instances

### combat ↔ entity relationship
- `combat.resolve_combat()` takes player HP and monster damage
- Returns updated HP, monster may be marked dead

### ui ↔ entity relationship
- `ui.render_map()` takes entities list for rendering
- `ui.render_ui()` takes player entity for stats display

## Data Flow

1. `main.py` → `game.py` creates Game instance
2. `game.py` → `level.py` loads initial level
3. `game.py` → `mapgen.py` generates map with guaranteed path
4. `game.py` → `input.py` processes player input
5. `game.py` → `combat.py` handles combat when player encounters monster
6. `game.py` → `ui.py` renders each frame

## Entry Point

```python
# main.py
from game import Game

if __name__ == "__main__":
    game = Game()
    game.run_game_loop()
```
