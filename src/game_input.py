import curses

from .config import KEY_MAPPING
from .game_types import Direction


def get_direction(scr) -> Direction | None:
    """Returns movement vector based on WASD keys."""
    key = scr.getch()
    if key in KEY_MAPPING:
        return KEY_MAPPING[key]
    return None


def handle_input(scr) -> str | None:
    """Returns command string based on input."""
    key = scr.getch()
    
    if key in (ord('w'), ord('W')):
        return 'move_up'
    elif key in (ord('s'), ord('S')):
        return 'move_down'
    elif key in (ord('a'), ord('A')):
        return 'move_left'
    elif key in (ord('d'), ord('D')):
        return 'move_right'
    elif key in (ord('q'), ord('Q')):
        return 'quit'
    
    return None
