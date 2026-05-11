# Type Definitions Module

## Overview

The `types.py` module defines core type annotations and dataclasses for the roguelike game. This provides type safety and a clear contract for the data structures used throughout the codebase.

## Type Aliases

### Coords
```python
Coords = NewType('Coords', tuple[int, int])
```
Represents a position on the game grid. Using `NewType` creates a distinct type that prevents accidental mixing with regular tuples.

### Direction
```python
Direction = NewType('Direction', tuple[int, int])
```
Represents a movement vector (dx, dy). Like Coords, this is a distinct type for safety.

## Enumerations

### TileType
```python
class TileType(Enum):
    WALL = '#'
    FLOOR = '.'
    DOOR = '+'
```
Represents the different types of tiles on the game map:
- `WALL` - Impassable terrain
- `FLOOR` - Walkable terrain
- `DOOR` - Level exit point

## Dataclasses

### Entity
Base class for all game entities:
```python
@dataclass
class Entity:
    name: str
    coords: Coords
```

### Player
Represents the player character:
```python
@dataclass
class Player(Entity):
    hp: int = PLAYER_START_HP
```
- Inherits `name` and `coords` from Entity
- `hp` - Health points (default: 100)

### Monster
Represents enemy creatures:
```python
@dataclass
class Monster(Entity):
    hp: int
    damage: int
```
- Inherits `name` and `coords` from Entity
- `hp` - Health points
- `damage` - Damage dealt to player on attack

### Chest
Represents treasure containers:
```python
@dataclass
class Chest(Entity):
    pass
```
- Inherits `name` and `coords` from Entity
- Restores 20-30 HP when opened

### Door
Represents level exits:
```python
@dataclass
class Door(Entity):
    pass
```
- Inherits `name` and `coords` from Entity
- Allows progression to next level

## Design Decisions

1. **NewType for Coords/Direction**: Creates type-safe representations that prevent accidental swaps with regular tuples while maintaining tuple-like behavior.

2. **Dataclasses**: All entity types use dataclasses for automatic generation of `__init__`, `__repr__`, and comparison methods.

3. **Inheritance Hierarchy**: Entity serves as a base class, with Player, Monster, Chest, and Door extending it with specific attributes.

4. **TileType as Enum**: Represents fixed tile types with clear semantic meaning and easy comparison.

## Usage

```python
from src.types import Coords, TileType, Player, Monster, Chest, Door

# Create coordinates
pos = Coords((10, 15))

# Create player
player = Player(name="hero", coords=Coords((1, 1)), hp=100)

# Create monster
orc = Monster(name="orc", coords=Coords((20, 20)), hp=30, damage=5)

# Create chest
treasure = Chest(name="treasure", coords=Coords((30, 30)))

# Create door
exit = Door(name="door", coords=Coords((40, 40)))

# Check tile type
if tile == TileType.DOOR:
    # Handle door interaction
    pass
```
