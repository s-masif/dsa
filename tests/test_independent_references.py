"""Checks against implementations written by other people, not by the author of the lessons.

1. NetworkX (a widely used, independently maintained graph library) for every graph algorithm.
2. TheAlgorithms/Python (MIT licence, pinned commit, fetched by tools/fetch_references.sh) for sorting, strings,
   dynamic programming, data structures, number theory, bits and caches. Skipped if the checkout is missing.

Each comparison runs on many random inputs with a fixed seed.
"""
import importlib.util
import itertools
import os
import random
import sys
from pathlib import Path

import networkx as nx
import pytest

from dsa import u05_hashing, u07_sliding_window, u08_prefix, u12_binary_search, u15_sorting, u16_backtracking
from dsa import u21_graphs as G
from dsa import u26_greedy_dp as DP
from dsa import u30_extended as X

rng = random.Random(2026)
INF = float("inf")


# ------------------------------------------------------------------ 1. NetworkX


def rand_digraph(n, m, wmax=9, wmin=0):
    return [(rng.randrange(n), rng.randrange(n), rng.randint(wmin, wmax)) for _ in range(m)]


def nx_digraph(n, edges):
    g = nx.DiGraph()
    g.add_nodes_from(range(n))
    for u, v, w in edges:  # keep the cheapest of parallel edges, as our code effectively does
        if not g.has_edge(u, v) or g[u][v]["weight"] > w:
            g.add_edge(u, v, weight=w)
    return g


def test_bfs_components_islands_vs_networkx():
    for _ in range(500):
        n = rng.randint(1, 12)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 20))]
        g = nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(edges)
        s = rng.randrange(n)
        ref = nx.single_source_shortest_path_length(g, s)
        assert G.bfs_distances(G.adjacency_list(n, edges), s) == [ref.get(v, -1) for v in range(n)]
        assert G.count_components(n, edges) == nx.number_connected_components(g)
    for _ in range(300):
        R, C = rng.randint(1, 7), rng.randint(1, 7)
        grid = [[rng.choice("01") for _ in range(C)] for _ in range(R)]
        g = nx.grid_2d_graph(R, C)
        g.remove_nodes_from([(r, c) for r in range(R) for c in range(C) if grid[r][c] == "0"])
        assert G.count_islands(grid) == nx.number_connected_components(g)


def test_topological_order_and_cycles_vs_networkx():
    for _ in range(500):
        n = rng.randint(1, 10)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 15))]
        g = nx.DiGraph()
        g.add_nodes_from(range(n))
        g.add_edges_from(edges)
        acyclic = nx.is_directed_acyclic_graph(g)
        assert (G.topological_order(n, edges) is not None) == acyclic
        assert G.has_directed_cycle(n, edges) == (not acyclic)


def test_shortest_paths_vs_networkx():
    for _ in range(400):
        n = rng.randint(1, 9)
        edges = rand_digraph(n, rng.randint(0, 20))
        g = nx_digraph(n, edges)
        s = rng.randrange(n)
        ref = nx.single_source_dijkstra_path_length(g, s)
        want = [ref.get(v, INF) for v in range(n)]
        assert G.dijkstra(n, edges, s) == want
        assert G.bellman_ford(n, edges, s)[0] == want
        e01 = [(u, v, w % 2) for u, v, w in edges]
        ref01 = nx.single_source_dijkstra_path_length(nx_digraph(n, e01), s)
        assert G.zero_one_bfs(n, e01, s) == [ref01.get(v, INF) for v in range(n)]
        fw = nx.floyd_warshall(g)
        assert G.floyd_warshall(n, edges) == [[fw[i][j] for j in range(n)] for i in range(n)]
    for _ in range(300):  # negative weights and negative cycles
        n = rng.randint(1, 7)
        edges = rand_digraph(n, rng.randint(0, 12), wmin=-4, wmax=8)
        edges = [(u, v, w) for u, v, w in edges if u != v]
        g = nx_digraph(n, edges)
        s = rng.randrange(n)
        dist, neg = G.bellman_ford(n, edges, s)
        reachable = nx.descendants(g, s) | {s}
        has_neg_reachable = any(
            sum(g[c[i]][c[(i + 1) % len(c)]]["weight"] for i in range(len(c))) < 0
            for c in nx.simple_cycles(g) if c[0] in reachable)
        assert neg == has_neg_reachable
        if not neg:
            ref = nx.single_source_bellman_ford_path_length(g, s)
            assert dist == [ref.get(v, INF) for v in range(n)]


def test_mst_vs_networkx():
    for _ in range(300):
        n = rng.randint(1, 9)
        edges = [(i, rng.randrange(i), rng.randint(1, 20)) for i in range(1, n)]
        edges += [(rng.randrange(n), rng.randrange(n), rng.randint(1, 20)) for _ in range(rng.randint(0, 12))]
        edges = [(u, v, w) for u, v, w in edges if u != v]
        g = nx.Graph()
        g.add_nodes_from(range(n))
        for u, v, w in edges:
            if not g.has_edge(u, v) or g[u][v]["weight"] > w:
                g.add_edge(u, v, weight=w)
        ref = sum(d["weight"] for _, _, d in nx.minimum_spanning_edges(g, data=True))
        assert G.kruskal(n, edges) == G.prim(n, edges) == ref


def test_scc_bridges_matching_euler_vs_networkx():
    for _ in range(400):
        n = rng.randint(1, 10)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 16))]
        dg = nx.DiGraph()
        dg.add_nodes_from(range(n))
        dg.add_edges_from(edges)
        assert {frozenset(c) for c in X.strongly_connected_components(n, edges)} == \
            {frozenset(c) for c in nx.strongly_connected_components(dg)}
        simple = sorted({tuple(sorted(e)) for e in edges if e[0] != e[1]})
        ug = nx.Graph()
        ug.add_nodes_from(range(n))
        ug.add_edges_from(simple)
        assert X.bridges(n, simple) == sorted(tuple(sorted(b)) for b in nx.bridges(ug))
    for _ in range(300):
        L, R = rng.randint(1, 7), rng.randint(1, 7)
        adj = [sorted(rng.sample(range(R), rng.randint(0, R))) for _ in range(L)]
        bg = nx.Graph()
        left = [("L", i) for i in range(L)]
        bg.add_nodes_from(left)
        bg.add_nodes_from(("R", j) for j in range(R))
        bg.add_edges_from((("L", i), ("R", j)) for i in range(L) for j in adj[i])
        ref = len(nx.bipartite.hopcroft_karp_matching(bg, top_nodes=left)) // 2
        assert X.max_bipartite_matching(L, adj, R) == ref
    for _ in range(300):  # build a random Eulerian trail, shuffle its edges, check ours uses each edge once
        k = rng.randint(1, 10)
        walk = [rng.choice("ABCD") for _ in range(k + 1)]
        tickets = list(zip(walk, walk[1:]))
        rng.shuffle(tickets)
        path = X.eulerian_path(tickets, walk[0])
        assert len(path) == len(tickets) + 1 and path[0] == walk[0]
        assert sorted(zip(path, path[1:])) == sorted(tickets)
        mg = nx.MultiDiGraph()
        mg.add_edges_from(tickets)
        assert nx.has_eulerian_path(mg)


# ------------------------------------------------------------------ 2. TheAlgorithms/Python

TA_DIR = os.environ.get("THEALGORITHMS_DIR", str(Path(__file__).resolve().parents[1] / ".cache" / "thealgorithms"))
needs_ta = pytest.mark.skipif(not Path(TA_DIR, "LICENSE.md").exists(),
                              reason="run tools/fetch_references.sh to enable TheAlgorithms cross-checks")


def ta(rel_path):
    """Import one file from TheAlgorithms by path, without adding its folders to sys.path."""
    path = Path(TA_DIR, rel_path)
    spec = importlib.util.spec_from_file_location("ta_" + rel_path.replace("/", "_")[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rand_str(alpha, lo, hi):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(lo, hi)))


@needs_ta
def test_strings_vs_thealgorithms():
    kmp, rk, zf = ta("strings/knuth_morris_pratt.py"), ta("strings/rabin_karp.py"), ta("strings/z_function.py")
    for _ in range(2000):
        text, pat = rand_str("abc", 0, 14), rand_str("abc", 1, 4)
        ours = X.find_all_kmp(text, pat)
        assert (ours[0] if ours else -1) == kmp.knuth_morris_pratt(text, pat)
        assert bool(X.find_all_rabin_karp(text, pat)) == rk.rabin_karp(pat, text)
        if text:
            assert X.z_function(text)[1:] == zf.z_function(text)[1:]


@needs_ta
def test_dp_vs_thealgorithms():
    ed, lcs = ta("dynamic_programming/edit_distance.py"), ta("dynamic_programming/longest_common_subsequence.py")
    lis = ta("dynamic_programming/longest_increasing_subsequence_o_nlogn.py")
    mps, mss = ta("dynamic_programming/max_product_subarray.py"), ta("dynamic_programming/max_subarray_sum.py")
    coins, wb = ta("dynamic_programming/minimum_coin_change.py"), ta("dynamic_programming/word_break.py")
    ks = ta("knapsack/knapsack.py")
    for _ in range(800):
        a, b = rand_str("abc", 0, 8), rand_str("abc", 0, 8)
        assert DP.edit_distance(a, b) == ed.EditDistance().min_dist_bottom_up(a, b)
        assert DP.lcs_length(a, b) == lcs.longest_common_subsequence(a, b)[0]
        nums = [rng.randint(-9, 9) for _ in range(rng.randint(1, 12))]
        assert DP.lis(nums) == lis.longest_increasing_subsequence_length(nums)
        assert u08_prefix.max_subarray(nums) == mss.max_subarray_sum(nums)
        assert u08_prefix.max_product_subarray(nums) == mps.max_product_subarray(nums)
        cs, amt = rng.sample(range(1, 8), rng.randint(1, 4)), rng.randint(0, 25)
        assert DP.coin_combinations(cs, amt) == coins.dp_count(cs, amt)
        words = list({rand_str("ab", 1, 3) for _ in range(3)})
        s = rand_str("ab", 1, 9)
        assert DP.word_break(s, words) == wb.word_break(s, words)
        n = rng.randint(1, 7)
        w = [rng.randint(1, 6) for _ in range(n)]
        v = [rng.randint(0, 9) for _ in range(n)]
        cap = rng.randint(0, 15)
        assert DP.knapsack(w, v, cap) == ks.knapsack(cap, w, v, n)
        assert DP.unbounded_knapsack(w, v, cap) == ks.knapsack(cap, w, v, n, allow_repetition=True)


@needs_ta
def test_sorting_and_search_vs_thealgorithms():
    ms, qs = ta("sorts/merge_sort.py"), ta("searches/quick_select.py")
    for _ in range(1000):
        a = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
        assert u15_sorting.merge_sort(a) == ms.merge_sort(a[:])
        if a:
            k = rng.randint(1, len(a))
            assert u15_sorting.kth_smallest(a, k, rng=rng) == qs.quick_select(a[:], k - 1)


@needs_ta
def test_structures_vs_thealgorithms():
    fw_mod = ta("data_structures/binary_tree/fenwick_tree.py")
    for _ in range(200):
        n = rng.randint(1, 20)
        a = [rng.randint(-9, 9) for _ in range(n)]
        ours, theirs = X.Fenwick(n), fw_mod.FenwickTree(a[:])
        for i, x in enumerate(a):
            ours.add(i, x)
        for _ in range(40):
            if rng.random() < 0.5:
                i, x = rng.randrange(n), rng.randint(-9, 9)
                ours.add(i, x - a[i])
                theirs.update(i, x)
                a[i] = x
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            assert ours.range_sum(l, r) == theirs.query(l, r + 1)  # theirs: half-open [l, r + 1)
    # LRU only: TheAlgorithms' LFU cache (commit 30507bb) raises an AssertionError on valid input, for example
    # capacity 2 with put 1, put 2, get 0, get 1, put 3, put 0, put 2. Our LFU is checked against a simple model
    # in test_u30_extended.py instead.
    lru_mod = ta("other/lru_cache.py")
    for _ in range(300):
        cap = rng.randint(1, 4)
        ours_lru, theirs_lru = X.LRUCache(cap), lru_mod.LRUCache(cap)
        for _ in range(60):
            k = rng.randint(0, 6)
            if rng.random() < 0.5:
                val = rng.randint(0, 99)
                ours_lru.put(k, val)
                theirs_lru.put(k, val)
            else:
                t = theirs_lru.get(k)
                assert ours_lru.get(k) == (-1 if t is None else t)


@needs_ta
def test_numbers_and_bits_vs_thealgorithms():
    # TheAlgorithms' gcd file needs Python 3.14 syntax; gcd is checked against math.gcd in test_u30_extended.py.
    sieve = ta("maths/sieve_of_eratosthenes.py")
    bk, miss = ta("bit_manipulation/count_1s_brian_kernighan_method.py"), ta("bit_manipulation/missing_number.py")
    for n in range(2, 300):
        assert [p for p in X.primes_up_to(n) if p < n] == [p for p in sieve.prime_sieve(n) if p < n]
    for _ in range(1000):
        x = rng.randint(0, 10**6)
        assert X.count_set_bits(x) == bk.get_1s_count(x)
        n = rng.randint(2, 30)
        vals = list(range(n + 1))
        vals.pop(rng.randint(1, n - 1))  # interior gap: both definitions agree
        rng.shuffle(vals)
        assert X.missing_number(vals) == miss.find_missing_number(vals)


@needs_ta
def test_backtracking_vs_thealgorithms():
    nq = ta("backtracking/n_queens.py")
    for n in range(1, 8):  # their solver counts solutions in a module-level variable
        nq.solution = []
        nq.solve([[0] * n for _ in range(n)], 0)
        assert u16_backtracking.count_n_queens(n) == len(nq.solution)
