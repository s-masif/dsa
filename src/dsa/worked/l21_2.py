"""Lesson 21.2 worked problems: BFS and DFS on graphs."""
from collections import deque

import networkx as nx

from dsa.u21_graphs import adjacency_list, bfs_distances, count_islands, minutes_to_rot
from dsa.worked import lc

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def _grid_graph(rows, cols, ok):
    """networkx graph of grid cells for which ok(r, c) is true, joined to open side neighbours (test helper)."""
    g = nx.Graph()
    for r in range(rows):
        for c in range(cols):
            if ok(r, c):
                g.add_node((r, c))
                for dr, dc in ((1, 0), (0, 1)):
                    if r + dr < rows and c + dc < cols and ok(r + dr, c + dc):
                        g.add_edge((r, c), (r + dr, c + dc))
    return g


def valid_path(n: int, edges: list[list[int]], source: int, destination: int) -> bool:
    return bfs_distances(adjacency_list(n, [tuple(e) for e in edges]), source)[destination] != -1


def _gen_edges(rng):
    n = rng.randint(1, 8)
    edges = [[rng.randrange(n), rng.randrange(n)] for _ in range(rng.randint(0, 8))]
    edges = [e for e in edges if e[0] != e[1]]
    return {"n": n, "edges": edges, "source": rng.randrange(n), "destination": rng.randrange(n)}


def _path_brute(n, edges, source, destination):
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(map(tuple, edges))
    return nx.has_path(g, source, destination)


lc(1971, brute=_path_brute, gen=_gen_edges)(valid_path)


def _gen_land(rng):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    return {"grid": [[rng.choice("01") for _ in range(cols)] for _ in range(rows)]}


lc(200, brute=lambda grid: nx.number_connected_components(
    _grid_graph(len(grid), len(grid[0]), lambda r, c: grid[r][c] == "1")), gen=_gen_land)(count_islands)


def _rot_brute(grid):
    grid = [row[:] for row in grid]
    minutes = 0
    while True:
        spread = [(r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v == 1 and any(
            0 <= r + dr < len(grid) and 0 <= c + dc < len(row) and grid[r + dr][c + dc] == 2 for dr, dc in STEPS)]
        if not spread:
            return -1 if any(1 in row for row in grid) else minutes
        for r, c in spread:
            grid[r][c] = 2
        minutes += 1


lc(994, brute=_rot_brute,
   gen=lambda rng: (lambda r, c: {"grid": [[rng.choice([0, 1, 1, 2]) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 4), rng.randint(1, 4)))(minutes_to_rot)


# --8<-- [start:lc733]
def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    old = image[sr][sc]
    if old == color:
        return image                    # nothing to do, and without this check the search would never stop
    rows, cols = len(image), len(image[0])
    image[sr][sc] = color               # recolouring a cell also marks it as visited
    stack = [(sr, sc)]
    while stack:
        r, c = stack.pop()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                image[nr][nc] = color
                stack.append((nr, nc))
    return image
# --8<-- [end:lc733]


def _fill_brute(image, sr, sc, color):
    rows, cols = len(image), len(image[0])
    g = _grid_graph(rows, cols, lambda r, c: image[r][c] == image[sr][sc])
    region = nx.node_connected_component(g, (sr, sc))
    return [[color if (r, c) in region else image[r][c] for c in range(cols)] for r in range(rows)]


def _gen_image(rng):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    return {"image": [[rng.randint(0, 2) for _ in range(cols)] for _ in range(rows)],
            "sr": rng.randrange(rows), "sc": rng.randrange(cols), "color": rng.randint(0, 2)}


lc(733, brute=_fill_brute, gen=_gen_image)(flood_fill)


# --8<-- [start:lc695]
def max_area_of_island(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen, best = set(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                seen.add((r, c))
                stack, area = [(r, c)], 0
                while stack:                         # one search = one island; count its cells
                    i, j = stack.pop()
                    area += 1
                    for di, dj in STEPS:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == 1 and (ni, nj) not in seen:
                            seen.add((ni, nj))
                            stack.append((ni, nj))
                best = max(best, area)
    return best
# --8<-- [end:lc695]


lc(695, brute=lambda grid: max((len(cc) for cc in nx.connected_components(
    _grid_graph(len(grid), len(grid[0]), lambda r, c: grid[r][c] == 1))), default=0),
   gen=lambda rng: (lambda r, c: {"grid": [[rng.randint(0, 1) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(max_area_of_island)


# --8<-- [start:lc547]
def find_circle_num(isConnected: list[list[int]]) -> int:  # noqa: N803
    n = len(isConnected)
    seen, provinces = [False] * n, 0
    for start in range(n):
        if seen[start]:
            continue
        provinces += 1                               # nobody reached this city yet: a new province
        seen[start] = True
        stack = [start]
        while stack:
            u = stack.pop()
            for v in range(n):                       # the matrix row lists u's neighbours
                if isConnected[u][v] and not seen[v]:
                    seen[v] = True
                    stack.append(v)
    return provinces
# --8<-- [end:lc547]


def _gen_matrix(rng):
    n = rng.randint(1, 7)
    m = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for _ in range(rng.randint(0, n)):
        i, j = rng.randrange(n), rng.randrange(n)
        m[i][j] = m[j][i] = 1
    return {"isConnected": m}


def _provinces_brute(isConnected):  # noqa: N803
    g = nx.Graph()
    g.add_nodes_from(range(len(isConnected)))
    g.add_edges_from((i, j) for i, row in enumerate(isConnected) for j, v in enumerate(row) if v)
    return nx.number_connected_components(g)


lc(547, brute=_provinces_brute, gen=_gen_matrix)(find_circle_num)


class Node:
    def __init__(self, val: int = 0, neighbors: list | None = None) -> None:
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


# --8<-- [start:lc133]
def clone_graph(node: Node | None) -> Node | None:
    if node is None:
        return None
    copies = {node: Node(node.val)}                  # original node -> its copy; also the visited set
    queue = deque([node])
    while queue:
        u = queue.popleft()
        for v in u.neighbors:
            if v not in copies:
                copies[v] = Node(v.val)              # first time we see v: make its copy and explore it later
                queue.append(v)
            copies[u].neighbors.append(copies[v])    # copy the edge u -> v
    return copies[node]
# --8<-- [end:lc133]


def clone_from_adjacency(adjList: list[list[int]]) -> list[list[int]]:  # noqa: N803
    """Test adapter: LeetCode writes the graph as adjacency lists of 1-based values."""
    nodes = [Node(i + 1) for i in range(len(adjList))]
    for i, nbrs in enumerate(adjList):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    copy = clone_graph(nodes[0] if nodes else None)
    if copy is None:
        return []
    found, queue = {copy.val: copy}, deque([copy])
    while queue:
        u = queue.popleft()
        assert all(u is not o for o in nodes), "the clone must not reuse original nodes"
        for v in u.neighbors:
            if v.val not in found:
                found[v.val] = v
                queue.append(v)
    return [[v.val for v in found[i].neighbors] for i in sorted(found)]


def _gen_adj(rng):
    n = rng.randint(0, 6)
    adj = [set() for _ in range(n)]
    for i in range(1, n):                            # connected, as LeetCode promises
        j = rng.randrange(i)
        adj[i].add(j + 1)
        adj[j].add(i + 1)
    for _ in range(rng.randint(0, n)):
        i, j = rng.randrange(n), rng.randrange(n)
        if i != j:
            adj[i].add(j + 1)
            adj[j].add(i + 1)
    return {"adjList": [sorted(s) for s in adj]}


lc(133, brute=lambda adjList: adjList, gen=_gen_adj)(clone_from_adjacency)  # noqa: N803


# --8<-- [start:lc542]
def update_matrix(mat: list[list[int]]) -> list[list[int]]:
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))                 # every 0 is a source at distance 0
    while queue:
        r, c = queue.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1         # first reached = nearest 0
                queue.append((nr, nc))
    return dist
# --8<-- [end:lc542]


def _nearest_zero_brute(mat):
    zeros = [(r, c) for r, row in enumerate(mat) for c, v in enumerate(row) if v == 0]
    return [[min(abs(r - zr) + abs(c - zc) for zr, zc in zeros) for c in range(len(mat[0]))] for r in range(len(mat))]


def _gen_binary(rng):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    mat = [[rng.randint(0, 1) for _ in range(cols)] for _ in range(rows)]
    mat[rng.randrange(rows)][rng.randrange(cols)] = 0                # at least one 0, as promised
    return {"mat": mat}


lc(542, brute=_nearest_zero_brute, gen=_gen_binary)(update_matrix)


# --8<-- [start:lc417]
def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    rows, cols = len(heights), len(heights[0])

    def reach(starts):
        """Cells from which water can flow to one of `starts`: search uphill from them."""
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for dr, dc in STEPS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen \
                        and heights[nr][nc] >= heights[r][c]:     # water flows from (nr, nc) down to (r, c)
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = reach([(r, 0) for r in range(rows)] + [(0, c) for c in range(cols)])
    atlantic = reach([(r, cols - 1) for r in range(rows)] + [(rows - 1, c) for c in range(cols)])
    return [[r, c] for r in range(rows) for c in range(cols) if (r, c) in pacific and (r, c) in atlantic]
# --8<-- [end:lc417]


def _flow_brute(heights):
    rows, cols = len(heights), len(heights[0])
    g = nx.DiGraph()
    for r in range(rows):
        for c in range(cols):
            g.add_node((r, c))
            for dr, dc in STEPS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and heights[nr][nc] <= heights[r][c]:
                    g.add_edge((r, c), (nr, nc))     # water flows downhill or level
    out = []
    for cell in g.nodes:
        reach = nx.descendants(g, cell) | {cell}
        if any(r == 0 or c == 0 for r, c in reach) and any(r == rows - 1 or c == cols - 1 for r, c in reach):
            out.append(list(cell))
    return out


lc(417, compare="sorted", brute=_flow_brute,
   gen=lambda rng: (lambda r, c: {"heights": [[rng.randint(0, 4) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(pacific_atlantic)


# --8<-- [start:lc130]
def solve(board: list[list[str]]) -> None:
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if (r in (0, rows - 1) or c in (0, cols - 1)) and board[r][c] == "O"]
    for r, c in stack:
        board[r][c] = "S"                            # safe: touches the border
    while stack:                                     # every "O" connected to a safe one is safe too
        r, c = stack.pop()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                board[nr][nc] = "S"
                stack.append((nr, nc))
    for r in range(rows):
        for c in range(cols):
            board[r][c] = "O" if board[r][c] == "S" else "X"   # the rest is surrounded: capture it
# --8<-- [end:lc130]


def _capture_brute(board):
    rows, cols = len(board), len(board[0])
    g = _grid_graph(rows, cols, lambda r, c: board[r][c] == "O")
    for comp in list(nx.connected_components(g)):
        if not any(r in (0, rows - 1) or c in (0, cols - 1) for r, c in comp):
            for r, c in comp:
                board[r][c] = "X"


lc(130, result="arg:board", brute=_capture_brute,
   gen=lambda rng: (lambda r, c: {"board": [[rng.choice("XO") for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(solve)


# --8<-- [start:lc127]
def ladder_length(beginWord: str, endWord: str, wordList: list[str]) -> int:  # noqa: N803
    words = set(wordList)
    if endWord not in words:
        return 0
    queue, seen = deque([(beginWord, 1)]), {beginWord}
    while queue:
        word, length = queue.popleft()
        if word == endWord:
            return length                            # BFS: the first time we reach it is the shortest
        for i in range(len(word)):
            for ch in "abcdefghijklmnopqrstuvwxyz":  # generate the neighbours instead of storing the graph
                nxt = word[:i] + ch + word[i + 1:]
                if nxt in words and nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, length + 1))
    return 0
# --8<-- [end:lc127]


def _ladder_brute(beginWord, endWord, wordList):  # noqa: N803
    nodes = set(wordList) | {beginWord}
    g = nx.Graph()
    g.add_nodes_from(nodes)
    g.add_edges_from((a, b) for a in nodes for b in nodes if a < b and sum(x != y for x, y in zip(a, b)) == 1)
    if endWord not in wordList:
        return 0
    try:
        return nx.shortest_path_length(g, beginWord, endWord) + 1
    except nx.NetworkXNoPath:
        return 0


def _gen_ladder(rng):
    def word():
        return "".join(rng.choice("abc") for _ in range(3))
    words = list({word() for _ in range(rng.randint(1, 10))})
    begin = word()
    while begin in words:
        begin = word()
    end = rng.choice(words + [word()])
    return {"beginWord": begin, "endWord": end if end != begin else words[0], "wordList": words}


lc(127, brute=_ladder_brute, gen=_gen_ladder)(ladder_length)
