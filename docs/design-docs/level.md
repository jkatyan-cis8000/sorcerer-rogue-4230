# Level State Management

## Overview

The level module manages game level state including grid layout, entities, and level transitions.

## Modules

### `src/level.py`

#### Classes

**`Level`**

Represents a single level in the game.

- **Attributes:**
  - `grid`: 2D list of `TileType` values
  - `start`: Starting coordinates for the player
  - `door`: Door coordinates
  - `monsters`: List of Monster entities
  - `chests`: List of Chest entities
  - `door_entity`: Door entity instance

#### Functions

**`load_level(level_num: int) -> Level`**

Loads a level by number, generating or loading the map and entities.

- **Parameters:**
  - `level_num`: Level index (1-based)
  
- **Returns:** Configured Level instance

**`update_level_state(level: Level, entities: list) -> Level`**

Updates level state based on player actions and entity positions.

- **Parameters:**
  - `level`: Current level state
  - `entities`: List of all entities (player, monsters, chests, door)
  
- **Returns:** Updated level state

## Level Lifecycle

1. `load_level()` creates initial level state
2. Game loop processes player actions
3. `update_level_state()` tracks changes
4. `next_level()` advances to next level

## Design Decisions

- Level stores both grid and entity lists for easy access
- State update is pure (returns new level) for immutability
- Level number allows for progressive difficulty
