import random
from dataclasses import dataclass
from typing import List

from .config import PLAYER_START_HP, HP_RESTORATION_MIN, HP_RESTORATION_MAX, MOVEMENT_COST
from .types import Player, TileType
from .level import Level, create_level, update_level, check_entity_interaction
from .combat import resolve_combat, damage_entity
from .game_ui import render_map, render_ui, clear_screen
from .entity import Monster, Chest, Door


@dataclass
class Game:
    player: Player
    current_level: Level
    entities: List[object]
    current_level_num: int = 1

    def run_game_loop(self) -> None:
        import curses
        
        def game_loop(stdscr):
            curses.curs_set(0)
            
            while True:
                clear_screen(stdscr)
                render_map(stdscr, self.current_level.grid, self.entities)
                render_ui(stdscr, self.player)
                
                key = stdscr.getch()
                
                if key == ord('q'):
                    break
                
                direction = None
                if key == ord('w'):
                    direction = (0, -1)
                elif key == ord('s'):
                    direction = (0, 1)
                elif key == ord('a'):
                    direction = (-1, 0)
                elif key == ord('d'):
                    direction = (1, 0)
                
                if direction:
                    self._handle_movement(direction)
                
                interacted = check_entity_interaction(self.current_level, self.player, self.entities)
                if interacted:
                    self._handle_interaction(interacted)
                
                self.current_level.update_level_state(self.player, self.entities)
        
        curses.wrapper(game_loop)

    def _handle_movement(self, direction: tuple[int, int]) -> None:
        x, y = self.player.coords
        dx, dy = direction
        new_x, new_y = x + dx, y + dy
        
        if 0 <= new_x < len(self.current_level.grid[0]) and 0 <= new_y < len(self.current_level.grid):
            if self.current_level.grid[new_y][new_x] != TileType.WALL:
                self.player.coords = (new_x, new_y)
                self.player.hp = min(PLAYER_START_HP, self.player.hp + MOVEMENT_COST)
                if self.player.coords == self.current_level.door:
                    self.next_level()

    def _handle_interaction(self, entity: object) -> None:
        if isinstance(entity, Monster):
            damage = entity.damage
            self.player.hp = resolve_combat(self.player.hp, damage)
            if damage_entity(entity, 10):
                self.entities.remove(entity)
        elif isinstance(entity, Chest):
            hp_restoration = random.randint(HP_RESTORATION_MIN, HP_RESTORATION_MAX)
            self.player.hp = min(PLAYER_START_HP, self.player.hp + hp_restoration)
            self.entities.remove(entity)
        elif isinstance(entity, Door):
            self.next_level()

    def next_level(self) -> None:
        self.current_level_num += 1
        new_player = Player(name="player", hp=self.player.hp, coords=self.player.coords)
        self.current_level, self.entities = create_level(self.current_level_num, new_player)
