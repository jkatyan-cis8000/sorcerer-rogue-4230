# Map Generation Algorithm

## Overview

The map generation module creates an 80x80 grid with a guaranteed path from the player's starting position to the door. The algorithm uses a randomized greedy pathcarving approach combined with random space filling to create interesting dungeon layouts.

## Architecture

```
generate_map() → (grid, start, door)
    ├── carve_random_path(grid, start, door)
    │   └── Carves approximate path using greedy direction choices
    └── fill_remaining_spaces(grid)
        └── Adds random floor tiles for dungeon feel

validate_path(grid, start, door) → bool
    └── BFS traversal to verify connectivity

carve_path(grid, start, door) → None
    └── DFS-based path carving to ensure connectivity
```

## Components

### `generate_map() -> tuple[list[list[TileType]], Coords, Coords]`

Generates a complete map with guaranteed path.

**Algorithm:**
1. Initialize 80x80 grid with walls
2. Set start at (1, 1) and door at (78, 78)
3. Carve approximate path from start to door using greedy selection
4. Fill remaining wall spaces with random floor tiles (15% chance)

**Path Carving Strategy:**
- Uses a randomized greedy approach that biases toward the target
- At each step, randomly chooses between moving toward target on X or Y axis
- If chosen axis is already aligned, moves on the other axis
- Includes bounds checking to stay within grid (1 to GRID_SIZE-2)

This creates a path that is generally direct but has some winding for natural feel.

### `validate_path(grid, start, door) -> bool`

Verifies path existence using BFS (Breadth-First Search).

**Algorithm:**
1. Initialize queue with start position
2. Mark start as visited
3. While queue not empty:
   - Dequeue position
   - If position is door, return True
   - Check all 4 cardinal directions
   - Enqueue valid unvisited floor/door positions
4. Return False if queue empty without finding door

**Time Complexity:** O(n) where n = GRID_SIZE²  
**Space Complexity:** O(n) for visited set and queue

### `carve_path(grid, start, door) -> None`

Ensures connectivity between start and door using DFS (Depth-First Search).

**Algorithm:**
1. Use DFS to find any valid path from start to door
2. Track visited positions to avoid cycles
3. Build path list during recursion
4. If path found, convert all wall tiles on path to floor tiles

**Key Properties:**
- Guarantees connectivity even if random filling broke the path
- Uses recursive DFS with backtracking
- Only modifies wall tiles, never removes floor tiles

## Design Decisions

### Why Randomized Greedy for Initial Path?

1. **Speed:** O(path_length) instead of full grid scan
2. **Simplicity:** Easy to understand and maintain
3. **Natural feel:** Winding path creates more interesting dungeons
4. **Predictable:** Always reaches target, unlike pure random walk

### Why DFS for Path Carving?

1. **Memory efficient:** Stack-based vs BFS's queue
2. **Early termination:** Found path immediately
3. **Simple implementation:** Natural recursive formulation

### Bounds Checking at (1, 1) to (78, 78)

Keeps path away from edges to:
- Allow space for adjacent tiles
- Prevent boundary issues in pathfinding
- Create buffer zone around map edges

## Testing Considerations

- `validate_path` should always return True after `generate_map`
- `carve_path` should never create cycles (no revisits)
- Path should never touch grid edges (0 or 79)
- Floor percentage should be ~15% + path length
