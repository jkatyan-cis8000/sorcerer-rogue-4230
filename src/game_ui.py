import curses

from .config import GRID_SIZE
from .game_types import Entity, Player, Monster, Chest, Door


def clear_screen(scr) -> None:
    """Clears the terminal screen."""
    scr.clear()


def render_map(scr, grid: list[list], entities: list[Entity]) -> None:
    """Draws the game state on 80x80 grid."""
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            tile = grid[y][x]
            if isinstance(tile, str):
                char = tile
            elif hasattr(tile, 'value'):
                char = tile.value
            else:
                char = '?'
            if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
                try:
                    scr.addch(y, x, char)
                except:
                    pass
    
    for entity in entities:
        x, y = entity.coords
        if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
            try:
                if isinstance(entity, Player):
                    scr.addch(y, x, '@')
                elif isinstance(entity, Monster):
                    scr.addch(y, x, 'M')
                elif isinstance(entity, Chest):
                    scr.addch(y, x, 'C')
                elif isinstance(entity, Door):
                    scr.addch(y, x, '+')
            except:
                pass


def render_ui(scr, player: Player) -> None:
    """Draws HP and monster stats."""
    try:
        scr.addstr(0, 0, f"HP: {player.hp}")
        scr.addstr(1, 0, "Level: 1")
        scr.addstr(2, 0, "WASD to move, Q to quit")
    except:
        pass
