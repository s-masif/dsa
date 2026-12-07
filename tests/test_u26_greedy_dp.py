import itertools
import random
from functools import lru_cache

from dsa.u17_trees import TreeNode
from dsa.u26_greedy_dp import (burst_balloons, can_partition, can_reach_end, coin_combinations, decode_ways,
                               edit_distance, fewest_coins, gas_station_start, grid_paths, knapsack, knapsack_1d, lcs_length,
                               lis, lis_quadratic, max_non_overlapping, max_profit_cooldown, min_assignment_cost,
                               min_jumps, rob, rob_brute, rob_memo, rob_table, rob_tree, trace_coins, trace_lcs,
                               trace_rob_table, unbounded_knapsack, word_break)

rng = random.Random(23)


def test_greedy():
    for _ in range(500):
        ivs = []
        for _ in range(rng.randint(0, 7)):
            s = rng.randint(0, 10)
            ivs.append([s, s + rng.randint(1, 4)])
        ref = max(len(c) for r in range(len(ivs) + 1) for c in itertools.combinations(ivs, r)
                  if all(a[1] <= b[0] or b[1] <= a[0] for a, b in itertools.combinations(c, 2)))
        assert max_non_overlapping(ivs) == ref
        jumps = [rng.randint(0, 3) for _ in range(rng.randint(1, 9))]
        # brute: BFS over positions
        dist = {0: 0}
        frontier = [0]
        while frontier:
            nxt = []
            for i in frontier:
                for k in range(1, jumps[i] + 1):
                    if i + k < len(jumps) and i + k not in dist:
                        dist[i + k] = dist[i] + 1
                        nxt.append(i + k)
            frontier = nxt
        last = len(jumps) - 1
        assert can_reach_end(jumps) == (last in dist)
        if last in dist:
            assert min_jumps(jumps) == dist[last]
        n = rng.randint(1, 6)
        gas = [rng.randint(0, 5) for _ in range(n)]
        cost = [rng.randint(0, 5) for _ in range(n)]
        ok = [s for s in range(n) if all(sum(gas[(s + t) % n] - cost[(s + t) % n] for t in range(m + 1)) >= 0
                                          for m in range(n))]
        got = gas_station_start(gas, cost)
        assert (got == -1 and not ok) or got in ok


def test_house_robber_versions():
    for _ in range(1000):
        h = [rng.randint(0, 20) for _ in range(rng.randint(0, 12))]
        ref = max(sum(h[i] for i in c) for r in range(len(h) + 1) for c in itertools.combinations(range(len(h)), r)
                  if all(b - a > 1 for a, b in zip(c, c[1:])))
        assert rob_brute(h) == rob_memo(h) == rob_table(h) == rob(h) == ref


def test_coins_words_decode():
    for _ in range(500):
        coins = rng.sample(range(1, 9), rng.randint(1, 4))
        amt = rng.randint(0, 20)

        @lru_cache(None)
        def fewest(a):
            if a == 0:
                return 0
            return min([fewest(a - c) + 1 for c in coins if c <= a] or [float("inf")])

        @lru_cache(None)
        def ways(a, i):  # combinations using coins[i:]
            if a == 0:
                return 1
            if i == len(coins):
                return 0
            return ways(a, i + 1) + (ways(a - coins[i], i) if coins[i] <= a else 0)
        f = fewest(amt)
        assert fewest_coins(coins, amt) == (f if f != float("inf") else -1)
        assert coin_combinations(coins, amt) == ways(amt, 0)
    assert word_break("leetcode", ["leet", "code"]) and not word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
    for _ in range(500):
        words = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 3))) for _ in range(3)]
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 8)))

        @lru_cache(None)
        def can(i):
            return i == len(s) or any(s.startswith(w, i) and can(i + len(w)) for w in words)
        assert word_break(s, words) == can(0)
    assert decode_ways("12") == 2 and decode_ways("226") == 3 and decode_ways("06") == 0 and decode_ways("10") == 1
    for _ in range(500):
        s = "".join(rng.choice("0123456") for _ in range(rng.randint(1, 8)))

        @lru_cache(None)
        def dec(i):
            if i == len(s):
                return 1
            total = dec(i + 1) if s[i] != "0" else 0
            if s[i] != "0" and i + 1 < len(s) and int(s[i:i + 2]) <= 26:
                total += dec(i + 2)
            return total
        assert decode_ways(s) == dec(0)


def test_two_dimensional():
    for _ in range(300):
        R, C = rng.randint(1, 5), rng.randint(1, 5)
        g = [[1 if rng.random() < 0.2 else 0 for _ in range(C)] for _ in range(R)]

        @lru_cache(None)
        def paths(r, c):
            if r >= R or c >= C or g[r][c]:
                return 0
            if (r, c) == (R - 1, C - 1):
                return 1
            return paths(r + 1, c) + paths(r, c + 1)
        assert grid_paths(g) == paths(0, 0)
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        subs = lambda s: {"".join(c) for r in range(len(s) + 1) for c in itertools.combinations(s, r)}
        assert lcs_length(a, b) == max(len(x) for x in subs(a) & subs(b))

        @lru_cache(None)
        def ed(i, j):
            if i == len(a):
                return len(b) - j
            if j == len(b):
                return len(a) - i
            if a[i] == b[j]:
                return ed(i + 1, j + 1)
            return 1 + min(ed(i + 1, j), ed(i, j + 1), ed(i + 1, j + 1))
        assert edit_distance(a, b) == ed(0, 0)
    assert edit_distance("horse", "ros") == 3 and edit_distance("intention", "execution") == 5


def test_knapsack_family():
    for _ in range(400):
        n = rng.randint(0, 7)
        w = [rng.randint(1, 6) for _ in range(n)]
        v = [rng.randint(0, 9) for _ in range(n)]
        cap = rng.randint(0, 15)
        ref = max(sum(v[i] for i in c) for r in range(n + 1) for c in itertools.combinations(range(n), r)
                  if sum(w[i] for i in c) <= cap)
        assert knapsack(w, v, cap) == knapsack_1d(w, v, cap) == ref

        @lru_cache(None)
        def unb(c):
            return max([0] + [v[i] + unb(c - w[i]) for i in range(n) if w[i] <= c])
        assert unbounded_knapsack(w, v, cap) == unb(cap)
        nums = [rng.randint(1, 9) for _ in range(rng.randint(0, 8))]
        ref_p = any(2 * sum(nums[i] for i in c) == sum(nums)
                    for r in range(len(nums) + 1) for c in itertools.combinations(range(len(nums)), r))
        assert can_partition(nums) == ref_p


def test_lis():
    assert lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4 and lis([]) == 0 and lis([7, 7, 7]) == 1
    for _ in range(1000):
        a = [rng.randint(0, 9) for _ in range(rng.randint(0, 10))]
        ref = max([len(c) for r in range(len(a) + 1) for c in itertools.combinations(a, r)
                   if all(x < y for x, y in zip(c, c[1:]))] or [0])
        assert lis(a) == lis_quadratic(a) == ref


def test_advanced():
    assert max_profit_cooldown([1, 2, 3, 0, 2]) == 3 and max_profit_cooldown([1]) == 0
    for _ in range(500):
        p = [rng.randint(0, 9) for _ in range(rng.randint(0, 8))]

        @lru_cache(None)
        def best(i, holding):
            if i >= len(p):
                return 0
            if holding:
                return max(best(i + 1, True), p[i] + best(i + 2, False))  # sell, then cooldown day
            return max(best(i + 1, False), -p[i] + best(i + 1, True))
        assert max_profit_cooldown(p) == best(0, False)
    assert burst_balloons([3, 1, 5, 8]) == 167 and burst_balloons([1, 5]) == 10
    for _ in range(200):
        b = [rng.randint(0, 6) for _ in range(rng.randint(0, 6))]

        def brute(xs):
            if not xs:
                return 0
            out = 0
            for k in range(len(xs)):
                left = xs[k - 1] if k > 0 else 1
                right = xs[k + 1] if k + 1 < len(xs) else 1
                out = max(out, left * xs[k] * right + brute(xs[:k] + xs[k + 1:]))
            return out
        assert burst_balloons(b) == brute(b)
    for _ in range(300):
        n = rng.randint(1, 6)
        cost = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
        assert min_assignment_cost(cost) == min(sum(cost[i][p[i]] for i in range(n))
                                                for p in itertools.permutations(range(n)))
    for _ in range(300):
        nodes = [TreeNode(rng.randint(0, 9)) for _ in range(rng.randint(0, 8))]
        for i in range(1, len(nodes)):
            while True:
                par = nodes[rng.randrange(i)]
                side = rng.choice(("left", "right"))
                if getattr(par, side) is None:
                    setattr(par, side, nodes[i])
                    break
        parent_pairs = {(id(p), id(c)) for p in nodes for c in (p.left, p.right) if c}
        best = 0
        for r in range(len(nodes) + 1):
            for c in itertools.combinations(nodes, r):
                ids = {id(x) for x in c}
                if not any(a in ids and b in ids for a, b in parent_pairs):
                    best = max(best, sum(x.val for x in c))
        assert rob_tree(nodes[0] if nodes else None) == best


def test_traces():
    assert trace_rob_table([2, 7, 9, 3, 1])["steps"][-1]["arrays"]["best"][0] == rob([2, 7, 9, 3, 1])
    assert trace_coins([1, 3, 4], 6)["steps"][-1]["arrays"]["need"][6] == fewest_coins([1, 3, 4], 6) == 2
    t = trace_lcs("ABCB", "BDCAB")
    assert t["steps"][-1]["arrays"]["B (i=4)"][-1] == lcs_length("ABCB", "BDCAB")


def test_counterexamples_stated_in_lessons():
    # 26.1: earliest-start and shortest-first rules fail; earliest-end is optimal
    def pick(ivs, key):
        chosen = []
        for iv in sorted(ivs, key=key):
            if all(iv[1] <= c[0] or c[1] <= iv[0] for c in chosen):
                chosen.append(iv)
        return len(chosen)
    a = [[0, 10], [1, 2], [3, 4]]
    assert pick(a, key=lambda iv: iv[0]) == 1 and max_non_overlapping(a) == 2
    b = [[0, 5], [4, 7], [6, 10]]
    assert pick(b, key=lambda iv: iv[1] - iv[0]) == 1 and max_non_overlapping(b) == 2
    # 26.1 / 27.3: largest-coin-first uses 3 coins for 6 with {1, 3, 4}; DP finds 2
    amount, greedy = 6, 0
    for c in (4, 3, 1):
        greedy += amount // c
        amount %= c
    assert greedy == 3 and fewest_coins([1, 3, 4], 6) == 2
    # 28.2: best-ratio greedy gets 30, knapsack DP gets 40
    assert knapsack([6, 5, 5], [30, 20, 20], 10) == 40
    # 27.3: combinations vs ordered sequences
    assert coin_combinations([1, 2], 3) == 2
