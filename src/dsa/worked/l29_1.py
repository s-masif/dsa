"""Lesson 29.1 worked problems: advanced DP families."""
import itertools
import re
from collections import deque
from functools import lru_cache

import networkx as nx

from dsa.u26_greedy_dp import burst_balloons, max_profit_cooldown, rob_tree
from dsa.worked import lc
from dsa.worked._trees import random_tree


def _trades_brute(prices, fee=0, cooldown=False):
    """Try every sequence of buy / sell / wait actions."""
    best = 0
    for actions in itertools.product("bsw", repeat=len(prices)):
        holding, profit, ok, rest = False, 0, True, False
        for p, a in zip(prices, actions):
            if a == "b":
                if holding or rest:
                    ok = False
                    break
                holding, profit = True, profit - p
            elif a == "s":
                if not holding:
                    ok = False
                    break
                holding, profit = False, profit + p - fee
                rest = cooldown
                continue
            rest = False
        if ok:
            best = max(best, profit)
    return best


lc(309, brute=lambda prices: _trades_brute(prices, cooldown=True),
   gen=lambda rng: {"prices": [rng.randint(1, 6) for _ in range(rng.randint(1, 7))]})(max_profit_cooldown)


# --8<-- [start:lc714]
def max_profit_fee(prices: list[int], fee: int) -> int:
    holding, free = float("-inf"), 0          # best profit so far, ending with / without a share
    for p in prices:
        holding, free = max(holding, free - p), max(free, holding + p - fee)   # pay the fee when selling
    return free
# --8<-- [end:lc714]


lc(714, brute=lambda prices, fee: _trades_brute(prices, fee=fee),
   gen=lambda rng: {"prices": [rng.randint(1, 8) for _ in range(rng.randint(1, 7))], "fee": rng.randint(0, 3)}
   )(max_profit_fee)


def _tree_rob_brute(root):
    nodes, parent = [], {}
    stack = [root]
    while stack:
        n = stack.pop()
        if n:
            nodes.append(n)
            for c in (n.left, n.right):
                if c:
                    parent[id(c)] = n
                    stack.append(c)
    best = 0
    for mask in range(1 << len(nodes)):
        chosen = {id(nodes[i]) for i in range(len(nodes)) if mask >> i & 1}
        if any(id(parent[c]) in chosen for c in chosen if c in parent):
            continue
        best = max(best, sum(n.val for n in nodes if id(n) in chosen))
    return best


lc(337, args={"root": "tree"}, brute=_tree_rob_brute,
   gen=lambda rng: {"root": random_tree(rng, 9, range(0, 10))})(rob_tree)


def _balloons_brute(nums):
    if not nums:
        return 0
    best = 0
    for k in range(len(nums)):      # burst balloon k first
        left = nums[k - 1] if k else 1
        right = nums[k + 1] if k + 1 < len(nums) else 1
        best = max(best, left * nums[k] * right + _balloons_brute(nums[:k] + nums[k + 1:]))
    return best


lc(312, brute=_balloons_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 6))]})(burst_balloons)


# --8<-- [start:lc329]
def longest_increasing_path(matrix: list[list[int]]) -> int:
    rows, cols = len(matrix), len(matrix[0])

    @lru_cache(maxsize=None)
    def longest_from(r: int, c: int) -> int:
        """Length of the longest strictly increasing path that starts at (r, c)."""
        best = 1
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + longest_from(nr, nc))   # values strictly increase, so no cycles
        return best

    return max(longest_from(r, c) for r in range(rows) for c in range(cols))
# --8<-- [end:lc329]


def _path_brute(matrix):
    g = nx.DiGraph()
    rows, cols = len(matrix), len(matrix[0])
    for r in range(rows):
        for c in range(cols):
            g.add_node((r, c))
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    g.add_edge((r, c), (nr, nc))
    return nx.dag_longest_path_length(g) + 1


lc(329, brute=_path_brute,
   gen=lambda rng: (lambda r, c: {"matrix": [[rng.randint(0, 9) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 4), rng.randint(1, 4)))(longest_increasing_path)


# --8<-- [start:lc1986]
def min_sessions(tasks: list[int], sessionTime: int) -> int:  # noqa: N803
    n = len(tasks)
    # best[mask]: for the tasks in mask, (fewest sessions, least time used in the last session)
    best = [(n + 1, 0)] * (1 << n)
    best[0] = (1, 0)                          # one empty session open
    for mask in range(1 << n):
        sessions, used = best[mask]
        for i in range(n):
            if mask >> i & 1:
                continue
            if used + tasks[i] <= sessionTime:
                option = (sessions, used + tasks[i])       # fits in the current session
            else:
                option = (sessions + 1, tasks[i])          # start a new session with it
            new = mask | 1 << i
            best[new] = min(best[new], option)             # fewer sessions first, then less time used
    return best[(1 << n) - 1][0]
# --8<-- [end:lc1986]


def _sessions_brute(tasks, sessionTime):  # noqa: N803
    n = len(tasks)
    for k in range(1, n + 1):
        for labels in itertools.product(range(k), repeat=n):           # which session each task goes in
            if all(sum(t for t, s in zip(tasks, labels) if s == j) <= sessionTime for j in range(k)):
                return k


def _gen_sessions(rng):
    limit = rng.randint(3, 8)
    return {"tasks": [rng.randint(1, limit) for _ in range(rng.randint(1, 6))], "sessionTime": limit}


lc(1986, brute=_sessions_brute, gen=_gen_sessions, trials=150)(min_sessions)


# --8<-- [start:lc847]
def shortest_path_length(graph: list[list[int]]) -> int:
    n = len(graph)
    full = (1 << n) - 1
    # state = (node we stand on, set of nodes visited so far); BFS because every edge costs 1
    start = [(v, 1 << v) for v in range(n)]   # we may start anywhere
    dist = {state: 0 for state in start}
    queue = deque(start)
    while queue:
        v, seen = queue.popleft()
        if seen == full:
            return dist[(v, seen)]
        for u in graph[v]:
            nxt = (u, seen | 1 << u)
            if nxt not in dist:
                dist[nxt] = dist[(v, seen)] + 1
                queue.append(nxt)
    return 0
# --8<-- [end:lc847]


def _visit_all_brute(graph):
    g = nx.Graph()
    g.add_nodes_from(range(len(graph)))
    g.add_edges_from((v, u) for v, nbrs in enumerate(graph) for u in nbrs)
    d = dict(nx.all_pairs_shortest_path_length(g))
    return min(sum(d[a][b] for a, b in itertools.pairwise(order)) for order in itertools.permutations(range(len(graph))))


def _gen_connected(rng):
    n = rng.randint(1, 6)
    adj = [set() for _ in range(n)]
    for i in range(1, n):
        j = rng.randrange(i)
        adj[i].add(j)
        adj[j].add(i)
    for _ in range(rng.randint(0, n)):
        a, b = rng.randrange(n), rng.randrange(n)
        if a != b:
            adj[a].add(b)
            adj[b].add(a)
    return {"graph": [sorted(s) for s in adj]}


lc(847, brute=_visit_all_brute, gen=_gen_connected)(shortest_path_length)


# --8<-- [start:lc10]
def is_match(s: str, p: str) -> bool:
    @lru_cache(maxsize=None)
    def match(i: int, j: int) -> bool:
        """Does s[i:] match the pattern p[j:]?"""
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")       # does the next character match?
        if j + 1 < len(p) and p[j + 1] == "*":
            # "x*": use it zero times (skip it), or use it once and stay on the same pattern position
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)
    return match(0, 0)
# --8<-- [end:lc10]


def _gen_pattern(rng):
    s = "".join(rng.choice("ab") for _ in range(rng.randint(1, 6)))
    p = ""
    for _ in range(rng.randint(1, 5)):
        p += rng.choice("ab.")
        if rng.random() < 0.4:
            p += "*"
    return {"s": s, "p": p}


lc(10, brute=lambda s, p: re.fullmatch(p, s) is not None, gen=_gen_pattern)(is_match)

