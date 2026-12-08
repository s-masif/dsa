"""Lesson 24.2 worked problems: 0-1 BFS."""
from collections import deque

import networkx as nx

from dsa.worked import lc


def _grid_dijkstra(rows, cols, cost):
    """Independent check: NetworkX Dijkstra on the grid, where cost(r, c, nr, nc) weighs each move."""
    g = nx.DiGraph()
    for r in range(rows):
        for c in range(cols):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols:
                    g.add_edge((r, c), (nr, nc), weight=cost(r, c, nr, nc))
    g.add_node((0, 0))
    return nx.shortest_path_length(g, (0, 0), (rows - 1, cols - 1), weight="weight")


# --8<-- [start:lc2290]
def minimum_obstacles(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                w = grid[nr][nc]                     # stepping onto an obstacle costs 1 removal, an empty cell 0
                if dist[r][c] + w < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + w
                    if w == 0:
                        dq.appendleft((nr, nc))      # same distance: front of the line
                    else:
                        dq.append((nr, nc))          # one more: back of the line
    return dist[rows - 1][cols - 1]
# --8<-- [end:lc2290]


def _gen_obstacles(rng):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    grid = [[rng.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
    grid[0][0] = grid[rows - 1][cols - 1] = 0        # the problem promises both corners are empty
    return {"grid": grid}


lc(2290, brute=lambda grid: _grid_dijkstra(len(grid), len(grid[0]), lambda r, c, nr, nc: grid[nr][nc]),
   gen=_gen_obstacles)(minimum_obstacles)


# --8<-- [start:lc1368]
ARROWS = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}   # 1 right, 2 left, 3 down, 4 up


def min_cost(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for arrow, (dr, dc) in ARROWS.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                w = 0 if grid[r][c] == arrow else 1  # following the sign is free; changing it costs 1
                if dist[r][c] + w < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + w
                    (dq.appendleft if w == 0 else dq.append)((nr, nc))
    return dist[rows - 1][cols - 1]
# --8<-- [end:lc1368]


def _arrow_cost(grid):
    def cost(r, c, nr, nc):
        return 0 if ARROWS[grid[r][c]] == (nr - r, nc - c) else 1
    return _grid_dijkstra(len(grid), len(grid[0]), cost)


lc(1368, brute=_arrow_cost,
   gen=lambda rng: (lambda r, c: {"grid": [[rng.randint(1, 4) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(min_cost)
