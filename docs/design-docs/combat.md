# Combat Mechanics

## Overview

The combat system handles player-monster encounters and entity damage resolution.

## Modules

### `src/combat.py`

#### Functions

**`resolve_combat(player_hp: int, monster_damage: int) -> int`**

Calculates player HP after taking damage from a monster.

- **Parameters:**
  - `player_hp`: Current player health points
  - `monster_damage`: Damage dealt by the monster
  
- **Returns:** New player HP value (player_hp - monster_damage)

**`damage_entity(entity, amount: int) -> bool`**

Applies damage to any entity and determines if it dies.

- **Parameters:**
  - `entity`: Any entity with an `hp` attribute
  - `amount`: Damage amount to apply
  
- **Returns:** `True` if entity HP <= 0 (dies), `False` otherwise

## Combat Flow

1. Player moves adjacent to a monster
2. `resolve_combat()` calculates damage taken
3. `damage_entity()` applies damage to the monster
4. If monster HP <= 0, it's removed from the level

## Design Decisions

- Simple subtraction-based damage (player_hp - monster_damage)
- Entities die when HP reaches 0 or below
- Combat is turn-based (damage applied on encounter)
