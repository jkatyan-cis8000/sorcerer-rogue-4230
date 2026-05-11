import random
from .game import Game
from .level import create_level
from .types import Player


def main():
    player = Player(name="player", hp=100, coords=(1, 1))
    level, entities = create_level(1, player)
    game = Game(player=player, current_level=level, entities=entities)
    game.run_game_loop()


if __name__ == "__main__":
    main()
