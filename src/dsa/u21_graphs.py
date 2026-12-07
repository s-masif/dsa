"""Lessons 21.1-25.1: graphs."""
import heapq
from collections import defaultdict, deque


# --8<-- [start:adjacency]
def adjacency_list(n: int, edges: list[tuple[int, int]], directed: bool = False) -> list[list[int]]:
    """Nodes are 0..n-1. graph[u] lists the neighbours of u."""
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)  # an undirected edge goes both ways
    return graph
# --8<-- [end:adjacency]


# --8<-- [start:bfs]
def bfs_distances(graph: list[list[int]], source: int) -> list[int]:
    """Fewest edges from source to every node (-1 if unreachable)."""
    dist = [-1] * len(graph)
    dist[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == -1:  # first time seen = shortest distance
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist
# --8<-- [end:bfs]


def trace_bfs(n: int, edges: list[tuple[int, int]], source: int) -> dict:
    graph = adjacency_list(n, edges)
    dist = [None] * n
    dist[source] = 0
    queue = deque([source])
    steps = [{"arrays": {"dist": dist[:], "queue": list(queue)}, "highlight": {"dist": [source]},
              "note": f"Start at node {source}: distance 0."}]
    while queue:
        u = queue.popleft()
        new = []
        for v in graph[u]:
            if dist[v] is None:
                dist[v] = dist[u] + 1
                queue.append(v)
                new.append(v)
        steps.append({"arrays": {"dist": dist[:], "queue": list(queue) or [None]}, "highlight": {"dist": new},
                      "pointers": {"u": ["dist", u]},
                      "note": f"Take node {u} (neighbours {graph[u]}). " +
                              (f"New: {new}, distance {dist[u] + 1}." if new else "No new nodes.")})
    return {"caption": f"Edges: {edges}. dist[v] = fewest edges from {source}; blank = not reached yet.",
            "arrays": [{"name": "dist", "values": dist}, {"name": "queue", "values": [], "showIndex": False}],
            "steps": steps}


# --8<-- [start:components]
def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    graph = adjacency_list(n, edges)
    seen = [False] * n
    count = 0
    for start in range(n):
        if seen[start]:
            continue
        count += 1  # a node nobody reached yet: a new component
        seen[start] = True
        stack = [start]
        while stack:  # iterative DFS: no recursion limit
            u = stack.pop()
            for v in graph[u]:
                if not seen[v]:
                    seen[v] = True  # mark when pushed, so nothing is pushed twice
                    stack.append(v)
    return count
# --8<-- [end:components]


# --8<-- [start:islands]
def count_islands(grid: list[list[str]]) -> int:
    rows, cols = len(grid), len(grid[0]) if grid else 0
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                islands += 1
                seen.add((r, c))
                stack = [(r, c)]
                while stack:
                    i, j = stack.pop()
                    for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                        if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == "1" and (ni, nj) not in seen:
                            seen.add((ni, nj))
                            stack.append((ni, nj))
    return islands
# --8<-- [end:islands]


# --8<-- [start:multi-source]
def minutes_to_rot(grid: list[list[int]]) -> int:
    """0 empty, 1 fresh, 2 rotten. Each minute rot spreads to adjacent fresh cells. -1 if some never rot."""
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # every source starts in the queue at time 0
            elif grid[r][c] == 1:
                fresh += 1
    grid = [row[:] for row in grid]  # do not modify the caller's grid
    minutes = 0
    while queue:
        r, c, t = queue.popleft()
        minutes = max(minutes, t)
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, t + 1))
    return minutes if fresh == 0 else -1
# --8<-- [end:multi-source]


# --8<-- [start:kahn]
def topological_order(n: int, edges: list[tuple[int, int]]) -> list[int] | None:
    """Order nodes so every edge u -> v has u first. None if there is a cycle."""
    graph = adjacency_list(n, edges, directed=True)
    indegree = [0] * n
    for u, v in edges:
        indegree[v] += 1
    ready = deque(u for u in range(n) if indegree[u] == 0)  # nothing must come before these
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1  # u is done, one requirement of v is met
            if indegree[v] == 0:
                ready.append(v)
    return order if len(order) == n else None  # leftovers are stuck in a cycle
# --8<-- [end:kahn]


# --8<-- [start:dfs-cycle]
def has_directed_cycle(n: int, edges: list[tuple[int, int]]) -> bool:
    graph = adjacency_list(n, edges, directed=True)
    WHITE, GREY, BLACK = 0, 1, 2  # unvisited, on the current path, finished
    color = [WHITE] * n
    for start in range(n):
        if color[start] != WHITE:
            continue
        color[start] = GREY
        stack = [(start, iter(graph[start]))]
        while stack:
            u, neighbours = stack[-1]
            v = next(neighbours, None)
            if v is None:  # all neighbours explored
                color[u] = BLACK
                stack.pop()
            elif color[v] == GREY:
                return True  # an edge back to the current path: a cycle
            elif color[v] == WHITE:
                color[v] = GREY
                stack.append((v, iter(graph[v])))
    return False
# --8<-- [end:dfs-cycle]


# --8<-- [start:dsu]
class DisjointSets:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))  # each node starts as its own set
        self.size = [1] * n

    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # path compression: point everything at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets of a and b. False if they were already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:  # union by size: small tree under big tree
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True
# --8<-- [end:dsu]


def trace_dsu(n: int, unions: list[tuple[int, int]]) -> dict:
    d = DisjointSets(n)
    steps = [{"arrays": {"parent": d.parent[:]}, "note": "Each node is its own root."}]
    for a, b in unions:
        ra, rb = d.find(a), d.find(b)
        merged = d.union(a, b)
        steps.append({"arrays": {"parent": d.parent[:]}, "highlight": {"parent": [a, b]},
                      "note": (f"union({a}, {b}): roots {ra} and {rb} differ; attach the smaller set's root."
                               if merged else f"union({a}, {b}): both already have root {ra}. Nothing to do "
                                              f"(this edge would close a cycle).")})
    return {"caption": "parent[i] = i means i is a root. Each set is one tree.",
            "arrays": [{"name": "parent", "values": list(range(n))}], "steps": steps}


# --8<-- [start:dijkstra]
def dijkstra(n: int, edges: list[tuple[int, int, int]], source: int) -> list[float]:
    """Shortest distances from source with non-negative edge weights. Edges are directed (u, v, w)."""
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # an outdated entry: u was already settled with a shorter distance
        for v, w in graph[u]:
            if d + w < dist[v]:  # relax the edge u -> v
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist
# --8<-- [end:dijkstra]


def trace_dijkstra(n, edges, source):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [None] * n
    dist[source] = 0
    heap, done, steps = [(0, source)], set(), []
    steps.append({"arrays": {"dist": dist[:], "heap": [f"({d},{u})" for d, u in sorted(heap)]},
                  "note": f"dist[{source}] = 0. Everything else unknown."})
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            steps.append({"arrays": {"dist": dist[:], "heap": [f"({a},{b})" for a, b in sorted(heap)] or [None]},
                          "note": f"Pop ({d},{u}): node {u} is already settled. Skip."})
            continue
        done.add(u)
        changed = []
        for v, w in graph[u]:
            if dist[v] is None or d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
                changed.append(f"{v}->{d + w}")
        steps.append({"arrays": {"dist": dist[:], "heap": [f"({a},{b})" for a, b in sorted(heap)] or [None]},
                      "pointers": {"settled": ["dist", u]}, "highlight": {"dist": sorted(done)},
                      "note": f"Pop ({d},{u}): node {u} is settled at {d}. " +
                              (f"Improved: {', '.join(changed)}." if changed else "No improvements.")})
    return {"caption": f"Edges (u, v, weight): {edges}. Bold = settled.",
            "arrays": [{"name": "dist", "values": dist}, {"name": "heap", "values": [], "showIndex": False}],
            "steps": steps}


# --8<-- [start:zero-one]
def zero_one_bfs(n: int, edges: list[tuple[int, int, int]], source: int) -> list[float]:
    """Shortest distances when every weight is 0 or 1 (directed edges)."""
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[source] = 0
    dq = deque([source])
    while dq:
        u = dq.popleft()
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    dq.appendleft(v)  # same distance: front
                else:
                    dq.append(v)  # one more: back
    return dist
# --8<-- [end:zero-one]


# --8<-- [start:bellman-ford]
def bellman_ford(n: int, edges: list[tuple[int, int, int]], source: int, max_edges: int | None = None):
    """Shortest distances allowing negative weights, using paths of at most max_edges edges (default n - 1).

    Returns (dist, has_negative_cycle). The cycle check is only meaningful when max_edges is None.
    """
    rounds = n - 1 if max_edges is None else max_edges
    dist = [float("inf")] * n
    dist[source] = 0
    for _ in range(rounds):
        prev = dist[:]  # relax from last round's values: at most one more edge per round
        for u, v, w in edges:
            if prev[u] + w < dist[v]:
                dist[v] = prev[u] + w
    negative_cycle = max_edges is None and any(dist[u] + w < dist[v] for u, v, w in edges)
    return dist, negative_cycle
# --8<-- [end:bellman-ford]


# --8<-- [start:floyd]
def floyd_warshall(n: int, edges: list[tuple[int, int, int]]) -> list[list[float]]:
    dist = [[0 if i == j else float("inf") for j in range(n)] for i in range(n)]
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)
    for k in range(n):  # allow k as an intermediate stop
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
# --8<-- [end:floyd]


# --8<-- [start:kruskal]
def kruskal(n: int, edges: list[tuple[int, int, int]]) -> int:
    """Total weight of a minimum spanning tree of a connected undirected graph."""
    sets = DisjointSets(n)
    total = used = 0
    for w, u, v in sorted((w, u, v) for u, v, w in edges):  # cheapest edges first
        if sets.union(u, v):  # skip edges that would close a cycle
            total += w
            used += 1
            if used == n - 1:
                break
    return total
# --8<-- [end:kruskal]


# --8<-- [start:prim]
def prim(n: int, edges: list[tuple[int, int, int]]) -> int:
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))
    in_tree = [False] * n
    heap = [(0, 0)]  # (cost to attach, node); start from node 0
    total = 0
    while heap:
        w, u = heapq.heappop(heap)
        if in_tree[u]:
            continue
        in_tree[u] = True
        total += w
        for edge in graph[u]:
            if not in_tree[edge[1]]:
                heapq.heappush(heap, edge)
    return total
# --8<-- [end:prim]


TRACES = {
    "graph-bfs": lambda: trace_bfs(7, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (5, 6)], 0),
    "dsu": lambda: trace_dsu(6, [(0, 1), (2, 3), (1, 3), (4, 5), (0, 2)]),
    "dijkstra": lambda: trace_dijkstra(5, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)], 0),
}
