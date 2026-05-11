# Pathfinding Algorithm

## Overview

This document describes the pathfinding algorithms used in the map generation module for verifying and ensuring connectivity between the player's starting position and the door.

## Algorithms

### BFS (Breadth-First Search) - Path Validation

**Function:** `validate_path(grid, start, door) -> bool`

**Purpose:** Determine if a path exists between two points.

**How it works:**
1. Start at the initial position
2. Explore all neighboring tiles at distance 1
3. Then explore all tiles at distance 2
4. Continue until target found or no more tiles

**Key properties:**
- Guarantees shortest path (in terms of steps)
- Explores in layers from source
- terminates immediately when target found

**Implementation details:**
```python
queue = deque([start])
visited = {start}
```
- Uses `deque` for O(1) popleft operations
- `visited` set prevents revisiting tiles

**Complexity:**
- Time: O(n) where n = GRID_SIZE² (worst case visits all tiles)
- Space: O(n) for queue and visited set

**Use case:** Verifying map validity after generation

### DFS (Depth-First Search) - Path Carving

**Function:** `carve_path(grid, start, door) -> None`

**Purpose:** Ensure connectivity by carving a path if none exists.

**How it works:**
1. Start at initial position
2. Try moving in one direction until blocked
3. Backtrack when no unvisited neighbors
4. Stop when target found

**Key properties:**
- May not find shortest path
- Uses less memory than BFS in practice
- Natural recursive formulation

**Implementation details:**
```python
def dfs(x, y):
    if (x, y) == door:
        path.append((x, y))
        return True
    
    visited.add((x, y))
    path.append((x, y))
    
    for dx, dy in directions:
        if dfs(x + dx, y + dy):
            return True
    
    path.pop()  # Backtrack
    return False
```
- Path list tracks current exploration path
- Backtracking removes failed path segments
- Only modifies wall tiles to floor

**Complexity:**
- Time: O(n) worst case
- Space: O(d) where d = path depth (call stack)

**Use case:** Repairing disconnected maps

## Directional Rules

Only cardinal directions are considered valid moves:
- Up: (0, -1)
- Down: (0, 1)
- Left: (-1, 0)
- Right: (1, 0)

Diagonal moves are intentionally excluded to:
- Maintain grid-aligned movement
- Simplify collision detection
- Match player movement system

## Tile Types

### Passable
- `FLOOR (".")` - Regular floor tile
- `DOOR ("+")` - Door tile

### Impassable
- `WALL ("#")` - Wall tile

## Boundary Conditions

Both algorithms enforce:
- `0 <= x < GRID_SIZE`
- `0 <= y < GRID_SIZE`

Attempts to step outside bounds are ignored.

## Correctness Guarantees

### validate_path
- Returns `True` iff at least one path exists
- Never returns `False` for valid paths (complete exploration)
- Never returns `True` without verification (exhaustive search)

### carve_path
- Never removes floor tiles (only adds)
- Never creates cycles (visited tracking)
- Guarantees connectivity if one is possible

## Performance Notes

For 80x80 grid (6400 tiles):
- BFS: ~6400 operations worst case
- DFS: ~6400 operations worst case
- Both complete in milliseconds

Memory usage:
- BFS: Up to ~3200 tiles in queue (half grid)
- DFS: Up to ~160 stack frames (path length)

Both are acceptable for map generation (not runtime).
