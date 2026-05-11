import curses

GRID_SIZE = 80
PLAYER_START_HP = 100
HP_RESTORATION_MIN = 20
HP_RESTORATION_MAX = 30
MOVEMENT_COST = 1

KEY_MAPPING = {
    ord('w'): (0, -1),
    ord('s'): (0, 1),
    ord('a'): (-1, 0),
    ord('d'): (1, 0),
}
