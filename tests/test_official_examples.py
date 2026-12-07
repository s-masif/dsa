"""Run our solutions on the worked examples printed in each problem statement (data/official_examples.json).

This checks that we understood each problem the same way LeetCode does, which the random brute-force tests cannot:
a brute force written from the same misunderstanding would agree with a wrong solution.
"""
import json
import math
from pathlib import Path

import pytest

from dsa import (u00_routine as R0, u05_hashing as H, u06_two_pointers as T, u07_sliding_window as W,
                 u08_prefix as P, u10_stacks as S, u12_binary_search as B, u13_intervals as I, u15_sorting as SO,
                 u16_backtracking as BT, u21_graphs as G, u26_greedy_dp as DP, u30_extended as X,
                 u36_mocks as M)
from dsa.u06_two_pointers import find_duplicate
from dsa.u21_graphs import kruskal

EXAMPLES = json.loads((Path(__file__).resolve().parents[1] / "data" / "official_examples.json").read_text())


def as_set(lists):
    return sorted(tuple(x) for x in lists)


def moved_zeroes(nums):
    nums = nums[:]
    T.move_zeroes(nums)
    return nums


def two_sum_sorted_pairs(nums, target):
    i, j = H.two_sum(nums, target)
    return sorted([i, j])


def network_delay(times, n, k):
    d = G.dijkstra(n + 1, [(u, v, w) for u, v, w in times], k)[1:]
    return -1 if math.inf in d else max(d)


def cheapest_within_k(n, flights, src, dst, k):
    d = G.bellman_ford(n, [tuple(f) for f in flights], src, max_edges=k + 1)[0][dst]
    return -1 if d == math.inf else d


def manhattan_mst(points):
    n = len(points)
    edges = [(i, j, abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]))
             for i in range(n) for j in range(i + 1, n)]
    return kruskal(n, edges)


# problem id -> (function of the example's named inputs, how to compare)
CASES = {
    1: (lambda nums, target: two_sum_sorted_pairs(nums, target), "sorted"),
    3: (lambda s: W.longest_unique_substring(s), "eq"),
    11: (lambda height: T.max_area(height), "eq"),
    15: (lambda nums: as_set(T.three_sum(nums)), "sets"),
    20: (lambda s: S.valid_brackets(s), "eq"),
    28: (lambda haystack, needle: (X.find_all_kmp(haystack, needle) or [-1])[0], "eq"),
    33: (lambda nums, target: B.search_rotated(nums, target), "eq"),
    39: (lambda candidates, target: as_set(BT.combination_sum(candidates, target)), "sets"),
    46: (lambda nums: as_set(BT.permutations(nums)), "sets"),
    47: (lambda nums: as_set(BT.permutations_unique(nums)), "sets"),
    52: (lambda n: BT.count_n_queens(n), "eq"),
    53: (lambda nums: P.max_subarray(nums), "eq"),
    56: (lambda intervals: I.merge_intervals(intervals), "eq"),
    57: (lambda intervals, newInterval: I.insert_interval(intervals, newInterval), "eq"),
    62: (lambda m, n: DP.grid_paths([[0] * n for _ in range(m)]), "eq"),
    63: (lambda obstacleGrid: DP.grid_paths(obstacleGrid), "eq"),
    72: (lambda word1, word2: DP.edit_distance(word1, word2), "eq"),
    76: (lambda s, t: W.min_window(s, t), "eq"),
    77: (lambda n, k: as_set(BT.combinations(n, k)), "sets"),
    78: (lambda nums: as_set(BT.subsets(nums)), "sets"),
    79: (lambda board, word: BT.word_exists([row[:] for row in board], word), "eq"),
    84: (lambda heights: S.largest_rectangle(heights), "eq"),
    90: (lambda nums: as_set(BT.subsets_with_duplicates(nums)), "sets"),
    91: (lambda s: DP.decode_ways(s), "eq"),
    121: (lambda prices: R0.max_profit(prices), "eq"),
    125: (lambda s: T.is_palindrome(s), "eq"),
    128: (lambda nums: M.longest_run(nums), "eq"),
    139: (lambda s, wordDict: DP.word_break(s, wordDict), "eq"),
    150: (lambda tokens: S.eval_rpn(tokens), "eq"),
    152: (lambda nums: P.max_product_subarray(nums), "eq"),
    153: (lambda nums: B.find_min_rotated(nums), "eq"),
    191: (lambda n: X.count_set_bits(n), "eq"),
    198: (lambda nums: DP.rob(nums), "eq"),
    204: (lambda n: len([p for p in X.primes_up_to(max(n - 1, 0))]), "eq"),
    207: (lambda numCourses, prerequisites:
          G.topological_order(numCourses, [(b, a) for a, b in prerequisites]) is not None, "eq"),
    209: (lambda target, nums: W.min_subarray_len(target, nums), "eq"),
    215: (lambda nums, k: SO.kth_smallest(nums, len(nums) - k + 1), "eq"),
    217: (lambda nums: H.contains_duplicate(nums), "eq"),
    238: (lambda nums: P.product_except_self(nums), "eq"),
    239: (lambda nums, k: S.window_maximums(nums, k), "eq"),
    242: (lambda s, t: H.is_anagram(s, t), "eq"),
    268: (lambda nums: X.missing_number(nums), "eq"),
    283: (lambda nums: moved_zeroes(nums), "eq"),
    287: (lambda nums: find_duplicate(nums), "eq"),
    300: (lambda nums: DP.lis(nums), "eq"),
    309: (lambda prices: DP.max_profit_cooldown(prices), "eq"),
    312: (lambda nums: DP.burst_balloons(nums), "eq"),
    322: (lambda coins, amount: DP.fewest_coins(coins, amount), "eq"),
    332: (lambda tickets: X.eulerian_path([tuple(t) for t in tickets], "JFK"), "eq"),
    338: (lambda n: X.bits_up_to(n), "eq"),
    347: (lambda nums, k: sorted(H.top_k_frequent(nums, k)), "sorted"),
    416: (lambda nums: DP.can_partition(nums), "eq"),
    424: (lambda s, k: W.longest_with_k_replacements(s, k), "eq"),
    518: (lambda amount, coins: DP.coin_combinations(coins, amount), "eq"),
    560: (lambda nums, k: P.count_subarrays_with_sum(nums, k), "eq"),
    643: (lambda nums, k: W.max_window_sum(nums, k) / k, "float"),
    704: (lambda nums, target: B.binary_search(nums, target), "eq"),
    739: (lambda temperatures: S.days_until_warmer(temperatures), "eq"),
    743: (lambda times, n, k: network_delay(times, n, k), "eq"),
    787: (lambda n, flights, src, dst, k: cheapest_within_k(n, flights, src, dst, k), "eq"),
    875: (lambda piles, h: B.min_eating_speed(piles, h), "eq"),
    994: (lambda grid: G.minutes_to_rot(grid), "eq"),
    1143: (lambda text1, text2: DP.lcs_length(text1, text2), "eq"),
    1192: (lambda n, connections: [list(b) for b in X.bridges(n, [tuple(c) for c in connections])], "sets"),
    1235: (lambda startTime, endTime, profit: M.job_profit(startTime, endTime, profit), "eq"),
    1584: (lambda points: manhattan_mst(points), "eq"),
}


def _stairs(n):
    """Climbing stairs = number of ordered sequences of 1s and 2s summing to n (lesson 27.3's ordered count)."""
    ways = [1] + [0] * n
    for a in range(1, n + 1):
        for step in (1, 2):
            if step <= a:
                ways[a] += ways[a - step]
    return ways[n]


CASES[70] = (lambda n: _stairs(n), "eq")

PARAMS = [(pid, i) for pid in sorted(CASES) for i in range(len(EXAMPLES.get(str(pid), [])))]


@pytest.mark.parametrize("pid,i", PARAMS, ids=[f"{p}-example{i + 1}" for p, i in PARAMS])
def test_official_example(pid, i):
    fn, mode = CASES[pid]
    ex = EXAMPLES[str(pid)][i]
    got = fn(**ex["input"])
    want = ex["output"]
    if mode == "sets":
        want = as_set(want)
        got = as_set(got) if got and not isinstance(got[0], tuple) else got
    elif mode == "sorted":
        want = sorted(want)
    elif mode == "float":
        assert abs(got - want) < 1e-5, (ex["raw_input"], got, want)
        return
    assert got == want, (ex["raw_input"], got, want)


def test_every_listed_problem_has_examples():
    missing = [pid for pid in CASES if not EXAMPLES.get(str(pid))]
    assert len(missing) <= 3, missing  # a few statements show examples in a format we do not parse
