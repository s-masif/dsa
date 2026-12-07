import itertools
import random

from dsa.u21_graphs import (DisjointSets, adjacency_list, bellman_ford, bfs_distances, count_components,
                            count_islands, dijkstra, floyd_warshall, has_directed_cycle, kruskal, minutes_to_rot, prim,
                            topological_order, trace_bfs, trace_dijkstra, trace_dsu, zero_one_bfs)

rng = random.Random(22)
INF = float("inf")


def rand_edges(n, m, directed=True, wmin=0, wmax=9):
    return [(rng.randrange(n), rng.randrange(n), rng.randint(wmin, wmax)) for _ in range(m)]


def brute_reach(n, edges):
    """Transitive closure by repeated expansion (independent of the code under test)."""
    reach = [{i} for i in range(n)]
    changed = True
    while changed:
        changed = False
        for u, v in edges:
            for s in reach:
                if u in s and v not in s:
                    s.add(v)
                    changed = True
    return reach


def test_bfs_and_components():
    for _ in range(400):
        n = rng.randint(1, 9)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 12))]
        g = adjacency_list(n, edges)
        fw = floyd_warshall(n, [(u, v, 1) for u, v in edges] + [(v, u, 1) for u, v in edges])
        s = rng.randrange(n)
        assert bfs_distances(g, s) == [d if d != INF else -1 for d in fw[s]]
        undirected = edges + [(v, u) for u, v in edges]
        comps = {frozenset(x) for x in brute_reach(n, undirected)}
        assert count_components(n, edges) == len(comps)
        d = DisjointSets(n)
        for u, v in edges:
            d.union(u, v)
        assert len({d.find(i) for i in range(n)}) == len(comps)


def test_islands_and_rot():
    assert count_islands([list("11000"), list("11000"), list("00100"), list("00011")]) == 3
    assert minutes_to_rot([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert minutes_to_rot([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert minutes_to_rot([[0, 2]]) == 0
    for _ in range(300):
        R, C = rng.randint(1, 5), rng.randint(1, 5)
        g = [[rng.choice([0, 1, 1, 2]) for _ in range(C)] for _ in range(R)]
        # brute simulation
        cur, t = [row[:] for row in g], 0
        while True:
            nxt = [row[:] for row in cur]
            for r in range(R):
                for c in range(C):
                    if cur[r][c] == 1 and any(0 <= r + a < R and 0 <= c + b < C and cur[r + a][c + b] == 2
                                              for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                        nxt[r][c] = 2
            if nxt == cur:
                break
            cur, t = nxt, t + 1
        ref = t if not any(1 in row for row in cur) else -1
        assert minutes_to_rot(g) == ref
        sgrid = [["1" if x else "0" for x in row] for row in g]
        cells = [(r, c) for r in range(R) for c in range(C) if sgrid[r][c] == "1"]
        d = DisjointSets(R * C)
        for r, c in cells:
            for a, b in ((r + 1, c), (r, c + 1)):
                if a < R and b < C and sgrid[a][b] == "1":
                    d.union(r * C + c, a * C + b)
        assert count_islands(sgrid) == len({d.find(r * C + c) for r, c in cells})


def test_topological_and_cycles():
    for _ in range(500):
        n = rng.randint(1, 8)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 10))]
        reach = brute_reach(n, edges)
        cyclic = any(u in reach[v] for u, v in edges)  # edge u->v and v reaches u
        order = topological_order(n, edges)
        assert (order is None) == cyclic == has_directed_cycle(n, edges)
        if order is not None:
            pos = {u: i for i, u in enumerate(order)}
            assert sorted(order) == list(range(n)) and all(pos[u] < pos[v] for u, v in edges)


def test_shortest_paths():
    for _ in range(400):
        n = rng.randint(1, 7)
        edges = rand_edges(n, rng.randint(0, 14))
        fw = floyd_warshall(n, edges)
        s = rng.randrange(n)
        assert dijkstra(n, edges, s) == fw[s]
        assert bellman_ford(n, edges, s)[0] == fw[s]
        e01 = [(u, v, w % 2) for u, v, w in edges]
        assert zero_one_bfs(n, e01, s) == floyd_warshall(n, e01)[s]
        k = rng.randint(0, 4)  # at most k edges: brute force over walks
        best = [INF] * n
        best[s] = 0

        def walk(u, used, cost):
            best[u] = min(best[u], cost)
            if used < k:
                for a, b, w in edges:
                    if a == u:
                        walk(b, used + 1, cost + w)
        walk(s, 0, 0)
        assert bellman_ford(n, edges, s, max_edges=k)[0] == best


def test_negative_cycle_detection():
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 1, 1)], 0)[1] is True
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -2)], 0)[1] is False
    assert bellman_ford(3, [(0, 1, 4), (0, 2, 5), (2, 1, -3)], 0)[0] == [0, 2, 5]


def test_mst():
    for _ in range(300):
        n = rng.randint(1, 6)
        edges = [(i, rng.randrange(i), rng.randint(1, 9)) for i in range(1, n)]  # spanning tree: connected
        edges += [(rng.randrange(n), rng.randrange(n), rng.randint(1, 9)) for _ in range(rng.randint(0, 6))]
        best = INF
        for combo in itertools.combinations(edges, n - 1):
            d = DisjointSets(n)
            if all(d.union(u, v) for u, v, _ in combo):
                best = min(best, sum(w for _, _, w in combo))
        if n == 1:
            best = 0
        assert kruskal(n, edges) == prim(n, edges) == best


def test_traces():
    assert trace_bfs(7, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (5, 6)], 0)["steps"][-1]["arrays"]["dist"] == \
        [0, 1, 1, 2, 3, None, None]
    t = trace_dsu(6, [(0, 1), (2, 3), (1, 3), (4, 5), (0, 2)])
    assert "already" in t["steps"][-1]["note"]
    dj = trace_dijkstra(5, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)], 0)
    assert dj["steps"][-1]["arrays"]["dist"] == [0, 3, 1, 4, 7]


def test_union_by_size_attaches_small_under_large():
    for _ in range(300):
        n = rng.randint(2, 30)
        d = DisjointSets(n)
        for _ in range(rng.randint(1, 40)):
            a, b = rng.randrange(n), rng.randrange(n)
            ra, rb = d.find(a), d.find(b)
            if ra == rb:
                continue
            big = ra if d.size[ra] >= d.size[rb] else rb
            total = d.size[ra] + d.size[rb]
            d.union(a, b)
            assert d.find(a) == big and d.size[big] == total
