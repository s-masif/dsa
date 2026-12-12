"""The templates to recite (lesson 38.2): each one is compared with an independent reference.

References are Python's standard library (bisect, heapq, itertools, collections), NetworkX, or a brute force
written here. The data file data/templates.yaml must point at real code, real lessons and real problems.
"""
import bisect
import heapq
import itertools
import random
import re
from collections import OrderedDict
from pathlib import Path

import networkx as nx
import pytest
import yaml

from dsa.u06_two_pointers import pair_with_sum
from dsa.u07_sliding_window import longest_unique_substring_shrink
from dsa.u08_prefix import count_subarrays_with_sum
from dsa.u10_stacks import next_greater, window_maximums
from dsa.u11_linked_lists import ListNode, from_list, has_cycle, reverse, to_list
from dsa.u12_binary_search import binary_search, first_true, lower_bound, upper_bound
from dsa.u13_intervals import merge_intervals
from dsa.u16_backtracking import combinations, permutations, subsets
from dsa.u17_trees import build, diameter, level_order
from dsa.u19_heaps import Trie, k_largest
from dsa.u21_graphs import (DisjointSets, adjacency_list, bfs_distances, count_islands, dijkstra, kruskal,
                            topological_order)
from dsa.u26_greedy_dp import fewest_coins, knapsack_1d, lcs_length, lis, rob_memo
from dsa.u30_extended import Fenwick, LRUCache, find_all_kmp

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = yaml.safe_load((ROOT / "data" / "templates.yaml").read_text(encoding="utf-8"))
PROBLEMS = {p["id"]: p for p in yaml.safe_load((ROOT / "data" / "problems.yaml").read_text(encoding="utf-8"))}
rng = random.Random(38)


# ---------- the data file ----------

def test_template_data_is_complete_and_points_at_real_things():
    ids = [t["id"] for t in TEMPLATES]
    assert len(ids) == len(set(ids))
    for t in TEMPLATES:
        path, section = t["snippet"].split(":")
        src = (ROOT / "src" / path).read_text(encoding="utf-8")
        assert f"[start:{section}]" in src and f"[end:{section}]" in src, t["id"]
        page = (ROOT / "docs" / t["page"]).read_text(encoding="utf-8")
        assert page.startswith(f"# {t['lesson']} "), t["id"]
        assert t["problem"] in PROBLEMS, t["id"]
        assert t["tier"] in ("core", "advanced")
        assert t["cue"] and t["trap"]
        assert len(t["read"]) >= 2, f"{t['id']} needs at least two published implementations"
    assert set(ids) == set(BEHAVIOUR), "every template needs a behaviour test below"


# ---------- behaviour, one check per template ----------

def check_binary_search():
    for _ in range(2000):
        nums = sorted(rng.sample(range(-50, 50), rng.randint(0, 20)))
        t = rng.randint(-55, 55)
        i = binary_search(nums, t)
        j = bisect.bisect_left(nums, t)
        assert (i == -1) == (j == len(nums) or nums[j] != t)
        if i != -1:
            assert nums[i] == t


def check_lower_bound():
    for _ in range(2000):
        nums = sorted(rng.choices(range(-10, 10), k=rng.randint(0, 20)))
        t = rng.randint(-12, 12)
        assert lower_bound(nums, t) == bisect.bisect_left(nums, t)
        assert upper_bound(nums, t) == bisect.bisect_right(nums, t)


def check_first_true():
    for _ in range(500):
        lo, hi = rng.randint(-20, 0), rng.randint(0, 20)
        cut = rng.randint(lo, hi + 1)
        expected = next((x for x in range(lo, hi + 1) if x >= cut), hi + 1)
        assert first_true(lo, hi, lambda x: x >= cut) == expected


def check_two_pointers():
    for _ in range(1000):
        nums = sorted(rng.choices(range(-20, 20), k=rng.randint(0, 12)))
        t = rng.randint(-30, 30)
        got = pair_with_sum(nums, t)
        exists = any(nums[i] + nums[j] == t for i, j in itertools.combinations(range(len(nums)), 2))
        assert (got is not None) == exists
        if got:
            assert got[0] < got[1] and nums[got[0]] + nums[got[1]] == t


def check_sliding_window():
    for _ in range(1000):
        s = "".join(rng.choices("abcd", k=rng.randint(0, 12)))
        best = max((j - i for i in range(len(s) + 1) for j in range(i, len(s) + 1)
                    if len(set(s[i:j])) == j - i), default=0)
        assert longest_unique_substring_shrink(s) == best


def check_prefix_hash():
    for _ in range(1000):
        nums = rng.choices(range(-3, 4), k=rng.randint(0, 12))
        k = rng.randint(-4, 4)
        brute = sum(sum(nums[i:j]) == k for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
        assert count_subarrays_with_sum(nums, k) == brute


def check_monotonic_stack():
    for _ in range(1000):
        nums = rng.choices(range(10), k=rng.randint(0, 12))
        brute = [next((y for y in nums[i + 1:] if y > x), -1) for i, x in enumerate(nums)]
        assert next_greater(nums) == brute


def check_monotonic_deque():
    for _ in range(1000):
        nums = rng.choices(range(-5, 6), k=rng.randint(1, 14))
        k = rng.randint(1, len(nums))
        assert window_maximums(nums, k) == [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


def check_reverse_list():
    for _ in range(300):
        values = rng.choices(range(9), k=rng.randint(0, 10))
        assert to_list(reverse(from_list(values))) == values[::-1]


def check_fast_slow():
    for _ in range(300):
        n = rng.randint(0, 10)
        nodes = [ListNode(i) for i in range(n)]
        for a, b in zip(nodes, nodes[1:]):
            a.next = b
        loop = n and rng.random() < 0.5
        if loop:
            nodes[-1].next = nodes[rng.randrange(n)]
        seen, cur = set(), nodes[0] if nodes else None  # reference: remember every node visited
        while cur and id(cur) not in seen:
            seen.add(id(cur))
            cur = cur.next
        assert has_cycle(nodes[0] if nodes else None) == (cur is not None)


def check_merge_intervals():
    for _ in range(1000):
        ivs = [sorted(rng.sample(range(20), 2)) for _ in range(rng.randint(0, 6))]
        got = merge_intervals([iv[:] for iv in ivs])
        covered = {x for a, b in ivs for x in range(2 * a, 2 * b + 1)}  # doubled, so touching ends stay joined
        assert {x for a, b in got for x in range(2 * a, 2 * b + 1)} == covered
        assert all(got[i][1] < got[i + 1][0] for i in range(len(got) - 1))


def check_subsets():
    for n in range(6):
        nums = list(range(n))
        expected = sorted(list(c) for r in range(n + 1) for c in itertools.combinations(nums, r))
        assert sorted(subsets(nums)) == expected


def check_combinations():
    for n in range(7):
        for k in range(n + 1):
            assert combinations(n, k) == [list(c) for c in itertools.combinations(range(1, n + 1), k)]


def check_permutations():
    for n in range(6):
        assert sorted(permutations(list(range(n)))) == sorted(list(p) for p in itertools.permutations(range(n)))


def random_tree_values(n):
    values = [0]
    for i in range(1, n):
        values.append(i if rng.random() < 0.75 else None)
    return values


def check_tree_dfs():
    for _ in range(300):
        values = random_tree_values(rng.randint(1, 15))
        root = build(values)
        g = nx.Graph()
        stack = [root]
        while stack:
            node = stack.pop()
            g.add_node(id(node))
            for child in (node.left, node.right):
                if child:
                    g.add_edge(id(node), id(child))
                    stack.append(child)
        assert diameter(root) == nx.diameter(g)


def check_tree_bfs():
    for _ in range(300):
        root = build(random_tree_values(rng.randint(0, 15)))
        by_depth = {}

        def walk(node, d):
            if node:
                by_depth.setdefault(d, []).append(node.val)
                walk(node.left, d + 1)
                walk(node.right, d + 1)

        walk(root, 0)
        assert level_order(root) == [by_depth[d] for d in sorted(by_depth)]


def check_heap_top_k():
    for _ in range(1000):
        nums = rng.choices(range(-20, 20), k=rng.randint(1, 15))
        k = rng.randint(1, len(nums))
        assert sorted(k_largest(nums, k)) == sorted(heapq.nlargest(k, nums))


def check_trie():
    for _ in range(200):
        words = {"".join(rng.choices("ab", k=rng.randint(1, 4))) for _ in range(rng.randint(0, 6))}
        trie = Trie()
        for w in words:
            trie.insert(w)
        for _ in range(20):  # LeetCode 208 promises non-empty words and prefixes
            q = "".join(rng.choices("ab", k=rng.randint(1, 4)))
            assert trie.search(q) == (q in words)
            assert trie.starts_with(q) == any(w.startswith(q) for w in words)


def check_graph_bfs():
    for _ in range(200):
        n = rng.randint(1, 10)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 15))]
        g = nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(edges)
        ref = nx.single_source_shortest_path_length(g, 0)
        assert bfs_distances(adjacency_list(n, edges), 0) == [ref.get(v, -1) for v in range(n)]


def check_grid_dfs():
    for _ in range(300):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        grid = [[rng.choice("01") for _ in range(cols)] for _ in range(rows)]
        g = nx.grid_2d_graph(rows, cols)
        g.remove_nodes_from([(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "0"])
        assert count_islands(grid) == nx.number_connected_components(g)


def check_topo_sort():
    for _ in range(300):
        n = rng.randint(1, 8)
        edges = list({(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 12))})
        g = nx.DiGraph()
        g.add_nodes_from(range(n))
        g.add_edges_from(edges)
        order = topological_order(n, edges)
        assert (order is not None) == nx.is_directed_acyclic_graph(g)
        if order is not None:
            pos = {v: i for i, v in enumerate(order)}
            assert sorted(order) == list(range(n)) and all(pos[u] < pos[v] for u, v in edges)


def check_union_find():
    for _ in range(300):
        n = rng.randint(1, 10)
        sets, g = DisjointSets(n), nx.Graph()
        g.add_nodes_from(range(n))
        for _ in range(rng.randint(0, 12)):
            a, b = rng.randrange(n), rng.randrange(n)
            assert sets.union(a, b) == (not nx.has_path(g, a, b))
            g.add_edge(a, b)
        for a in range(n):
            for b in range(n):
                assert (sets.find(a) == sets.find(b)) == nx.has_path(g, a, b)


def check_dijkstra():
    for _ in range(200):
        n = rng.randint(1, 8)
        edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 9)) for _ in range(rng.randint(0, 15))]
        g = nx.DiGraph()
        g.add_nodes_from(range(n))
        for u, v, w in edges:  # keep the cheapest of parallel edges, as a shortest path would
            if not g.has_edge(u, v) or g[u][v]["weight"] > w:
                g.add_edge(u, v, weight=w)
        ref = nx.single_source_dijkstra_path_length(g, 0)
        assert dijkstra(n, edges, 0) == [ref.get(v, float("inf")) for v in range(n)]


def check_memo():
    for _ in range(300):
        houses = rng.choices(range(10), k=rng.randint(0, 10))
        best = max(sum(houses[i] for i in pick) for r in range(len(houses) + 1)
                   for pick in itertools.combinations(range(len(houses)), r)
                   if all(b - a > 1 for a, b in zip(pick, pick[1:])))
        assert rob_memo(houses) == best


def check_dp_1d():
    for _ in range(200):
        coins = rng.sample(range(1, 8), rng.randint(1, 3))
        amount = rng.randint(0, 20)
        best = min((sum(c) for c in itertools.product(*(range(amount // x + 1) for x in coins))
                    if sum(k * x for k, x in zip(c, coins)) == amount), default=-1)
        assert fewest_coins(coins, amount) == best


def check_dp_2d():
    for _ in range(300):
        a = "".join(rng.choices("abc", k=rng.randint(0, 6)))
        b = "".join(rng.choices("abc", k=rng.randint(0, 6)))
        subseqs = {"".join(c) for r in range(len(a) + 1) for c in itertools.combinations(a, r)}

        def is_subseq(s, t):
            it = iter(t)
            return all(ch in it for ch in s)

        assert lcs_length(a, b) == max(len(s) for s in subseqs if is_subseq(s, b))


def check_knapsack():
    for _ in range(300):
        n = rng.randint(0, 6)
        w = [rng.randint(1, 6) for _ in range(n)]
        v = [rng.randint(0, 9) for _ in range(n)]
        cap = rng.randint(0, 12)
        best = max(sum(v[i] for i in pick) for r in range(n + 1) for pick in itertools.combinations(range(n), r)
                   if sum(w[i] for i in pick) <= cap)
        assert knapsack_1d(w, v, cap) == best


def check_lis():
    for _ in range(300):
        nums = rng.choices(range(6), k=rng.randint(0, 9))
        best = max((r for r in range(len(nums) + 1) for c in itertools.combinations(nums, r)
                    if all(x < y for x, y in zip(c, c[1:]))), default=0)
        assert lis(nums) == best


def check_kmp():
    for _ in range(1000):
        text = "".join(rng.choices("ab", k=rng.randint(0, 14)))
        pat = "".join(rng.choices("ab", k=rng.randint(1, 4)))
        assert find_all_kmp(text, pat) == [i for i in range(len(text)) if text.startswith(pat, i)]


def check_fenwick():
    for _ in range(100):
        n = rng.randint(1, 12)
        values, tree = [0] * n, Fenwick(n)
        for _ in range(30):
            i, d = rng.randrange(n), rng.randint(-5, 5)
            values[i] += d
            tree.add(i, d)
            a = rng.randrange(n)
            b = rng.randrange(a, n)
            assert tree.range_sum(a, b) == sum(values[a:b + 1])


def check_lru():
    for _ in range(100):
        cap = rng.randint(1, 4)
        cache, model = LRUCache(cap), OrderedDict()  # reference model: Python's OrderedDict
        for _ in range(40):
            key = rng.randint(0, 6)
            if rng.random() < 0.5:
                expected = model.get(key, -1)
                if key in model:
                    model.move_to_end(key)
                assert cache.get(key) == expected
            else:
                value = rng.randint(0, 99)
                cache.put(key, value)
                model[key] = value
                model.move_to_end(key)
                if len(model) > cap:
                    model.popitem(last=False)


def check_kruskal():
    for _ in range(200):
        n = rng.randint(1, 8)
        g = nx.Graph()
        g.add_nodes_from(range(n))
        edges = [(i - 1, i, rng.randint(0, 9)) for i in range(1, n)]  # a path keeps it connected
        edges += [(rng.randrange(n), rng.randrange(n), rng.randint(0, 9)) for _ in range(rng.randint(0, 10))]
        edges = [(u, v, w) for u, v, w in edges if u != v]
        for u, v, w in edges:
            if not g.has_edge(u, v) or g[u][v]["weight"] > w:
                g.add_edge(u, v, weight=w)
        ref = sum(d["weight"] for _, _, d in nx.minimum_spanning_tree(g).edges(data=True))
        assert kruskal(n, edges) == ref


BEHAVIOUR = {
    "binary-search": check_binary_search, "lower-bound": check_lower_bound, "first-true": check_first_true,
    "two-pointers": check_two_pointers, "sliding-window": check_sliding_window, "prefix-hash": check_prefix_hash,
    "monotonic-stack": check_monotonic_stack, "monotonic-deque": check_monotonic_deque,
    "reverse-list": check_reverse_list, "fast-slow": check_fast_slow, "merge-intervals": check_merge_intervals,
    "subsets": check_subsets, "combinations": check_combinations, "permutations": check_permutations,
    "tree-dfs": check_tree_dfs, "tree-bfs": check_tree_bfs, "heap-top-k": check_heap_top_k, "trie": check_trie,
    "graph-bfs": check_graph_bfs, "grid-dfs": check_grid_dfs, "topo-sort": check_topo_sort,
    "union-find": check_union_find, "dijkstra": check_dijkstra, "memo": check_memo, "dp-1d": check_dp_1d,
    "dp-2d": check_dp_2d, "knapsack": check_knapsack, "lis": check_lis, "kmp": check_kmp,
    "fenwick": check_fenwick, "lru": check_lru, "kruskal": check_kruskal,
}


@pytest.mark.parametrize("template_id", sorted(BEHAVIOUR))
def test_template_behaviour(template_id):
    BEHAVIOUR[template_id]()


def test_trap_examples_really_are_bugs():
    """Two 'trap' lines in the data file, shown to be real failures."""
    def buggy_search(nums, target):  # while lo < hi with the closed-range updates
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1
    assert buggy_search([2, 4], 4) == -1 and binary_search([2, 4], 4) == 1

    def store_first(nums, k):  # storing the prefix before counting
        seen, total, count = {0: 1}, 0, 0
        for x in nums:
            total += x
            seen[total] = seen.get(total, 0) + 1
            count += seen.get(total - k, 0)
        return count
    assert store_first([1, 2], 0) == 2 and count_subarrays_with_sum([1, 2], 0) == 0


def test_templates_page_lists_every_template():
    page = (ROOT / "docs" / "memory" / "templates.md").read_text(encoding="utf-8")
    assert '--8<-- "templates-list.md"' in page
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    from memory_pages import render_templates
    text = render_templates()
    for t in TEMPLATES:
        assert f'--8<-- "{t["snippet"]}"' in text
        assert re.search(r"\{#" + re.escape(t["id"]) + r"\}", text)
