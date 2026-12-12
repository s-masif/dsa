"""Numbers quoted in the lesson text that aren't covered by another test."""
from functools import lru_cache


def test_uncached_tribonacci_call_counts():  # lesson 14.2
    @lru_cache(maxsize=None)
    def calls(n):  # calls made by the plain recursive tribonacci with base cases 0, 1, 2
        return 1 if n <= 2 else 1 + calls(n - 1) + calls(n - 2) + calls(n - 3)
    assert calls(20) == 128_287
    assert calls(30) > 56_000_000


def test_cheapest_flights_needs_previous_round_copy():  # lesson 24.3
    import json
    from pathlib import Path
    examples = json.loads((Path(__file__).resolve().parents[1] / "data" / "official_examples.json").read_text())["787"]

    def without_copy(n, flights, src, dst, k):
        dist = [float("inf")] * n
        dist[src] = 0
        for _ in range(k + 1):
            for u, v, w in flights:
                dist[v] = min(dist[v], dist[u] + w)
        return -1 if dist[dst] == float("inf") else dist[dst]
    wrong = sum(without_copy(**ex["input"]) != ex["output"] for ex in examples)
    assert (wrong, len(examples)) == (2, 3)


def test_randomized_set_get_random_is_uniform():  # lesson 35.1, LeetCode 380
    import random
    from collections import Counter

    from dsa.worked.l35_1 import RandomizedSet
    s = RandomizedSet(random.Random(380))
    for v in (1, 2, 3, 4):
        s.insert(v)
    s.remove(2)
    counts = Counter(s.get_random() for _ in range(30000))
    assert set(counts) == {1, 3, 4}
    assert all(abs(c / 30000 - 1 / 3) < 0.02 for c in counts.values())


# ---- Round 3 lessons -------------------------------------------------------------------------------------------

def test_one_line_swap_with_computed_index_is_wrong():
    """6.3: `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]` writes to the wrong seat."""
    nums = [3, 1, 2]
    i = 0
    nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]
    assert nums != [2, 1, 3]                      # what a correct swap of seats 0 and 2 would give
    nums = [3, 1, 2]
    home = nums[i] - 1
    nums[i], nums[home] = nums[home], nums[i]
    assert nums == [2, 1, 3]


def test_greedy_bigger_end_loses_predict_the_winner():
    """29.2: on [1, 5, 233, 7], always taking the bigger end loses for player 1, though optimal play wins."""
    from dsa.worked.l29_2 import predict_the_winner
    row, totals, turn = [1, 5, 233, 7], [0, 0], 0
    while row:
        totals[turn] += row.pop(0) if row[0] >= row[-1] else row.pop()
        turn ^= 1
    assert totals[0] < totals[1]
    assert predict_the_winner([1, 5, 233, 7])


def test_stone_game_first_player_always_wins():
    """29.2: with an even number of piles and an odd total, the DP always says the first player wins."""
    import random
    from dsa.worked.l29_2 import stone_game
    rng = random.Random(5)
    for _ in range(500):
        piles = [rng.randint(1, 50) for _ in range(2 * rng.randint(1, 8))]
        if sum(piles) % 2 == 0:
            piles[0] += 1
        assert stone_game(piles)


def test_nim_with_moves_up_to_five_loses_on_multiples_of_six():
    """29.2 check-yourself answer."""
    win = [False] * 200
    for s in range(1, 200):
        win[s] = any(not win[s - t] for t in range(1, 6) if t <= s)
    assert [s for s in range(200) if not win[s]] == list(range(0, 200, 6))


def test_binary_lifting_jumps_for_22():
    """33.2 check-yourself: 22 = 16 + 4 + 2."""
    assert [1 << j for j in range(5) if 22 >> j & 1] == [2, 4, 16]


def test_one_row_knapsack_low_to_high_reuses_items():
    """37.5: looping capacities upwards in a one-row 0/1 knapsack lets an item be used twice."""
    def reachable(nums, target, upwards):
        ok = [True] + [False] * target
        for x in nums:
            order = range(x, target + 1) if upwards else range(target, x - 1, -1)
            for s in order:
                ok[s] = ok[s] or ok[s - x]
        return ok[target]
    assert reachable([1], 2, upwards=True) is True      # 1 + 1: the single item counted twice
    assert reachable([1], 2, upwards=False) is False


def test_continuous_subarray_sum_needs_earliest_index():
    """36.5 mock 11: keeping the latest index instead of the earliest misses [0, 0] with k = 1."""
    from dsa.worked.l36_5 import check_subarray_sum

    def overwriting(nums, k):
        seen, run = {0: -1}, 0
        for i, x in enumerate(nums):
            run = (run + x) % k
            if run in seen and i - seen[run] >= 2:
                return True
            seen[run] = i
        return False
    assert check_subarray_sum([0, 0], 1) is True
    assert overwriting([0, 0], 1) is False


def test_longest_substring_abba():
    """36.5 mock 1: 'abba' -> 2, and the window must ignore copies that are already outside it."""
    from dsa.worked.l36_5 import length_of_longest_substring
    assert length_of_longest_substring("abba") == 2


def test_greedy_coin_change_fails_on_1_3_4():
    """27.3 follow-up: largest coin first uses 3 coins for 6 with coins 1, 3, 4; the best is 2."""
    from dsa.u26_greedy_dp import fewest_coins
    left, used = 6, 0
    for c in (4, 3, 1):
        used += left // c
        left %= c
    assert used == 3 and fewest_coins([1, 3, 4], 6) == 2


def test_counting_bits_recurrences_and_power_of_two():
    """30.1 follow-ups."""
    bits = [0] * 1025
    for i in range(1, 1025):
        bits[i] = bits[i >> 1] + (i & 1)
        assert bits[i] == bits[i & (i - 1)] + 1 == bin(i).count("1")
    assert [n for n in range(1, 1025) if n & (n - 1) == 0] == [1 << k for k in range(11)]


def test_fenwick_linear_build_matches_repeated_adds():
    """32.1 follow-up: the O(n) build gives the same tree as n separate additions."""
    import random
    rng = random.Random(2)
    for _ in range(50):
        vals = [rng.randint(-9, 9) for _ in range(rng.randint(1, 40))]
        n = len(vals)
        slow = [0] * (n + 1)
        for i, v in enumerate(vals, 1):
            j = i
            while j <= n:
                slow[j] += v
                j += j & -j
        fast = [0] + vals[:]
        for i in range(1, n + 1):
            parent = i + (i & -i)
            if parent <= n:
                fast[parent] += fast[i]
        assert fast == slow


def test_sort_colors_bug_example():
    """6.2: moving `mid` after the swap with `high` leaves [1, 2, 0] unsorted; the real solution sorts it."""
    from dsa.worked.l06_2 import sort_colors

    def buggy(nums):
        low = mid = 0
        high = len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
                mid += 1                     # the bug
        return nums
    assert buggy([1, 2, 0]) == [1, 0, 2]
    good = [1, 2, 0]
    sort_colors(good)
    assert good == [0, 1, 2]


def test_python_bitwise_precedence_claims():
    """Lessons 3.4 and 30.1: in Python, & binds tighter than ==, and - binds tighter than <<."""
    import ast
    tree = ast.parse("x & 1 == 0", mode="eval").body
    assert isinstance(tree, ast.Compare) and isinstance(tree.left, ast.BinOp)
    x = 4
    assert (x & 1 == 0) is True
    n = 3
    assert (1 << n - 1) == 4 and ((1 << n) - 1) == 7
