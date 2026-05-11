from dataclasses import dataclass
from typing import Optional

from .types import Coords, Entity


@dataclass
class CombatResult:
    new_hp: int
    monster_dead: bool


def resolve_combat(player_hp: int, monster_damage: int) -> int:
    """Returns new player HP after taking damage."""
    return max(0, player_hp - monster_damage)


def damage_entity(entity, amount: int) -> bool:
    """Applies damage to entity. Returns True if dead."""
    if hasattr(entity, 'hp'):
        entity.hp -= amount
        return entity.hp <= 0
    return False
