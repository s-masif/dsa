"""Lesson 24.1 worked problems: Dijkstra's algorithm."""
import heapq
import itertools

import networkx as nx

from dsa.u21_graphs import dijkstra
from dsa.worked import lc


# --8<-- [start:lc743]
def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    dist = dijkstra(n + 1, [tuple(t) for t in times], k)[1:]   # nodes are numbered 1..n
    slowest = max(dist)
    return -1 if slowest == float("inf") else slowest            # some node is never reached
# --8<-- [end:lc743]


def _delay_brute(times, n, k):
    g = nx.DiGraph()
    g.add_nodes_from(range(1, n + 1))
    g.add_weighted_edges_from(map(tuple, times))
    d = nx.single_source_dijkstra_path_length(g, k)
    return max(d.values()) if len(d) == n else -1


def _gen_times(rng):
    n = rng.randint(1, 6)
    pairs = {(rng.randint(1, n), rng.randint(1, n)) for _ in range(rng.randint(0, 12))}
    return {"times": [[u, v, rng.randint(0, 9)] for u, v in pairs if u != v], "n": n, "k": rng.randint(1, n)}


lc(743, brute=_delay_brute, gen=_gen_times)(network_delay_time)


# --8<-- [start:lc1631]
def minimum_effort_path(heights: list[list[int]]) -> int:
    rows, cols = len(heights), len(heights[0])
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]                                # (effort of the best route so far, row, column)
    while heap:
        e, r, c = heapq.heappop(heap)
        if (r, c) == (rows - 1, cols - 1):
            return e                                  # popped = settled: this is the least possible effort
        if e > effort[r][c]:
            continue                                  # an outdated entry
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                step = max(e, abs(heights[nr][nc] - heights[r][c]))   # a route's cost is its biggest climb
                if step < effort[nr][nc]:
                    effort[nr][nc] = step
                    heapq.heappush(heap, (step, nr, nc))
    return 0
# --8<-- [end:lc1631]


def _effort_brute(heights):
    rows, cols = len(heights), len(heights[0])
    for limit in sorted({abs(a - b) for row in heights for a in row for col in heights for b in col} | {0}):
        g = nx.Graph()
        g.add_node((0, 0))
        for r in range(rows):
            for c in range(cols):
                for nr, nc in ((r + 1, c), (r, c + 1)):
                    if nr < rows and nc < cols and abs(heights[nr][nc] - heights[r][c]) <= limit:
                        g.add_edge((r, c), (nr, nc))
        if (rows - 1, cols - 1) in g and nx.has_path(g, (0, 0), (rows - 1, cols - 1)):
            return limit


lc(1631, brute=_effort_brute,
   gen=lambda rng: (lambda r, c: {"heights": [[rng.randint(1, 9) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 4), rng.randint(1, 4)))(minimum_effort_path)


# --8<-- [start:lc1514]
def max_probability(n: int, edges: list[list[int]], succProb: list[float],  # noqa: N803
                    start: int, end: int) -> float:
    graph = [[] for _ in range(n)]
    for (a, b), p in zip(edges, succProb):
        graph[a].append((b, p))
        graph[b].append((a, p))
    best = [0.0] * n
    best[start] = 1.0
    heap = [(-1.0, start)]                       # negate: heapq pops the smallest, we want the largest
    while heap:
        neg, u = heapq.heappop(heap)
        p = -neg
        if u == end:
            return p
        if p < best[u]:
            continue
        for v, q in graph[u]:
            if p * q > best[v]:                       # multiplying by q <= 1 never makes a route more likely
                best[v] = p * q
                heapq.heappush(heap, (-best[v], v))
    return 0.0
# --8<-- [end:lc1514]


def _prob_brute(n, edges, succProb, start, end):  # noqa: N803
    g = nx.Graph()
    g.add_nodes_from(range(n))
    for (a, b), p in zip(edges, succProb):
        if not g.has_edge(a, b) or g[a][b]["p"] < p:
            g.add_edge(a, b, p=p)
    best = 0.0
    for path in nx.all_simple_paths(g, start, end):
        prob = 1.0
        for a, b in itertools.pairwise(path):
            prob *= g[a][b]["p"]
        best = max(best, prob)
    return best


def _gen_prob(rng):
    n = rng.randint(2, 6)
    pairs = list({tuple(sorted(rng.sample(range(n), 2))) for _ in range(rng.randint(0, 8))})
    a, b = rng.sample(range(n), 2)
    return {"n": n, "edges": [list(p) for p in pairs], "succProb": [rng.choice([0.1, 0.25, 0.5, 0.8, 1.0])
                                                                    for _ in pairs],
            "start": a, "end": b}


lc(1514, compare="float", brute=_prob_brute, gen=_gen_prob)(max_probability)


# --8<-- [start:lc778]
def swim_in_water(grid: list[list[int]]) -> int:
    n = len(grid)
    seen = {(0, 0)}
    heap = [(grid[0][0], 0, 0)]                       # (the highest cell on the route so far, row, column)
    while heap:
        t, r, c = heapq.heappop(heap)
        if (r, c) == (n - 1, n - 1):
            return t
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc))
                heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
    return -1
# --8<-- [end:lc778]


def _swim_brute(grid):
    n = len(grid)
    for t in range(n * n):
        g = nx.Graph()
        cells = [(r, c) for r in range(n) for c in range(n) if grid[r][c] <= t]
        g.add_nodes_from(cells)
        g.add_edges_from(((r, c), (r + dr, c + dc)) for r, c in cells for dr, dc in ((1, 0), (0, 1))
                         if (r + dr, c + dc) in g)
        if (0, 0) in g and (n - 1, n - 1) in g and nx.has_path(g, (0, 0), (n - 1, n - 1)):
            return t


def _gen_swim(rng):
    n = rng.randint(1, 4)
    values = rng.sample(range(n * n), n * n)          # a permutation of 0..n*n - 1, as the problem promises
    return {"grid": [values[r * n:(r + 1) * n] for r in range(n)]}


lc(778, brute=_swim_brute, gen=_gen_swim)(swim_in_water)
