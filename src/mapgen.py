import random
from typing import Optional
from collections import deque

from .config import GRID_SIZE
from .types import TileType, Coords


def generate_map() -> tuple[list[list[TileType]], Coords, Coords]:
    grid = [[TileType.WALL for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    
    start: Coords = (1, 1)
    door: Coords = (GRID_SIZE - 2, GRID_SIZE - 2)
    
    carve_random_path(grid, start, door)
    
    fill_remaining_spaces(grid)
    
    return grid, start, door


def carve_random_path(grid: list[list[TileType]], start: Coords, door: Coords) -> None:
    x, y = start
    grid[y][x] = TileType.FLOOR
    
    while (x, y) != door:
        grid[y][x] = TileType.FLOOR
        
        dx = door[0] - x
        dy = door[1] - y
        
        if random.random() < 0.5:
            step_x = 1 if dx > 0 else -1 if dx < 0 else 0
            step_y = 0
        else:
            step_x = 0
            step_y = 1 if dy > 0 else -1 if dy < 0 else 0
        
        x += step_x
        y += step_y
        
        x = max(1, min(GRID_SIZE - 2, x))
        y = max(1, min(GRID_SIZE - 2, y))
    
    grid[y][x] = TileType.FLOOR


def fill_remaining_spaces(grid: list[list[TileType]]) -> None:
    for y in range(1, GRID_SIZE - 1):
        for x in range(1, GRID_SIZE - 1):
            if grid[y][x] == TileType.WALL:
                if random.random() < 0.15:
                    grid[y][x] = TileType.FLOOR


def validate_path(grid: list[list[TileType]], start: Coords, door: Coords) -> bool:
    queue = deque([start])
    visited = {start}
    
    while queue:
        x, y = queue.popleft()
        
        if (x, y) == door:
            return True
        
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
                if grid[ny][nx] != TileType.WALL and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny))
    
    return False


def carve_path(grid: list[list[TileType]], start: Coords, door: Coords) -> None:
    visited = set()
    path = []
    
    def dfs(x: int, y: int) -> bool:
        if (x, y) == door:
            path.append((x, y))
            return True
        
        if not (0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE):
            return False
        
        if grid[y][x] == TileType.WALL or (x, y) in visited:
            return False
        
        visited.add((x, y))
        path.append((x, y))
        
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            if dfs(x + dx, y + dy):
                return True
        
        path.pop()
        return False
    
    if dfs(start[0], start[1]):
        for px, py in path:
            if grid[py][px] == TileType.WALL:
                grid[py][px] = TileType.FLOOR
