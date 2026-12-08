"""Lesson 25.1 worked problems: minimum spanning trees."""
import networkx as nx

from dsa.worked import lc


# --8<-- [start:lc1584]
def min_cost_connect_points(points: list[list[int]]) -> int:
    n = len(points)
    in_tree = [False] * n
    attach = [float("inf")] * n          # cheapest edge joining each point to the tree built so far
    attach[0] = 0
    total = 0
    for _ in range(n):                   # add one point per round: Prim without a heap, O(n^2)
        u = min((i for i in range(n) if not in_tree[i]), key=attach.__getitem__)
        in_tree[u] = True
        total += attach[u]
        ux, uy = points[u]
        for v in range(n):
            if not in_tree[v]:
                cost = abs(ux - points[v][0]) + abs(uy - points[v][1])
                if cost < attach[v]:
                    attach[v] = cost     # u offers v a cheaper connection
    return total
# --8<-- [end:lc1584]


def _mst_brute(points):
    g = nx.Graph()
    g.add_nodes_from(range(len(points)))
    for i, (x1, y1) in enumerate(points):
        for j in range(i + 1, len(points)):
            x2, y2 = points[j]
            g.add_edge(i, j, weight=abs(x1 - x2) + abs(y1 - y2))
    return int(sum(d["weight"] for _, _, d in nx.minimum_spanning_edges(g, data=True)))


lc(1584, brute=_mst_brute,
   gen=lambda rng: {"points": [list(p) for p in {(rng.randint(-6, 6), rng.randint(-6, 6))
                                                 for _ in range(rng.randint(1, 8))}]})(min_cost_connect_points)
