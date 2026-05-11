import random
from dataclasses import dataclass
from typing import Optional

from .config import GRID_SIZE, PLAYER_START_HP, MOVEMENT_COST
from .game_types import Coords, TileType, Entity
from .entity import Player, Monster, Chest, Door
from .mapgen import generate_map


@dataclass
class Level:
    grid: list[list]
    start: Coords
    door: Coords
    monsters: list[Monster]
    chests: list[Chest]
    door_entity: Door

    def update_level_state(self, player: Player, entities: list) -> None:
        pass


def create_level(level_num: int, player: Player) -> tuple[Level, list]:
    grid, start, door = generate_map()
    
    monsters = _generate_monsters(start, door, grid)
    chests = _generate_chests(start, door, grid)
    door_entity = Door(name="door", coords=door)
    
    level = Level(grid=grid, start=start, door=door, monsters=monsters, chests=chests, door_entity=door_entity)
    
    player.coords = start
    
    return level, [player] + monsters + chests + [door_entity]


def _generate_monsters(start: Coords, door: Coords, grid: list[list]) -> list[Monster]:
    monsters: list[Monster] = []
    num_monsters = 5
    
    for i in range(num_monsters):
        while True:
            x = random.randint(1, GRID_SIZE - 2)
            y = random.randint(1, GRID_SIZE - 2)
            
            if grid[y][x] == TileType.FLOOR and (x, y) != start and (x, y) != door:
                if all(abs(mx - x) + abs(my - y) > 5 for mx, my in [start, door]):
                    monsters.append(Monster(name=f"monster_{i}", hp=20, coords=(x, y), damage=10))
                    break
    
    return monsters


def _generate_chests(start: Coords, door: Coords, grid: list[list]) -> list[Chest]:
    chests: list[Chest] = []
    num_chests = 3
    
    for i in range(num_chests):
        while True:
            x = random.randint(1, GRID_SIZE - 2)
            y = random.randint(1, GRID_SIZE - 2)
            
            if grid[y][x] == TileType.FLOOR and (x, y) != start and (x, y) != door:
                if all(abs(cx - x) + abs(cy - y) > 3 for cx, cy in [start, door]):
                    chests.append(Chest(name=f"chest_{i}", coords=(x, y)))
                    break
    
    return chests


def update_level(level: Level, entities: list, player: Player) -> Level:
    level.grid = [row[:] for row in level.grid]
    
    return level


def check_entity_interaction(level: Level, player: Player, entities: list) -> Optional[Entity]:
    for entity in entities:
        if entity.coords == player.coords and entity.name != "player":
            return entity
    return None


def load_level(level_num: int) -> Level:
    grid, start, door = generate_map()
    
    monsters = _generate_monsters(start, door, grid)
    chests = _generate_chests(start, door, grid)
    door_entity = Door(name="door", coords=door)
    
    player = Player(name="player", hp=PLAYER_START_HP, coords=start)
    
    return Level(grid=grid, start=start, door=door, monsters=monsters, chests=chests, door_entity=door_entity)
