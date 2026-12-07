"""Lessons 26.1-29.1: greedy algorithms and dynamic programming."""
from bisect import bisect_left
from functools import lru_cache


# ---------------------------------------------------------------- 26.1 greedy

# --8<-- [start:activity]
def max_non_overlapping(intervals: list[list[int]]) -> int:
    """Most intervals [start, end) that can be chosen with no two overlapping."""
    count, last_end = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):  # earliest end first
        if start >= last_end:  # compatible with everything chosen so far
            count += 1
            last_end = end
    return count
# --8<-- [end:activity]


# --8<-- [start:jump]
def can_reach_end(jumps: list[int]) -> bool:
    """jumps[i] = longest jump from i. Can we reach the last index from index 0?"""
    furthest = 0
    for i, j in enumerate(jumps):
        if i > furthest:
            return False  # i itself cannot be reached
        furthest = max(furthest, i + j)
    return True


def min_jumps(jumps: list[int]) -> int:
    """Fewest jumps to reach the last index (assumed reachable)."""
    count, current_end, furthest = 0, 0, 0
    for i in range(len(jumps) - 1):
        furthest = max(furthest, i + jumps[i])
        if i == current_end:  # must jump now; jump to the best place found in this range
            count += 1
            current_end = furthest
    return count
# --8<-- [end:jump]


# --8<-- [start:gas]
def gas_station_start(gas: list[int], cost: list[int]) -> int:
    """Index from which a full loop is possible, or -1."""
    if sum(gas) < sum(cost):
        return -1
    start, tank = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:  # cannot get from start to i + 1: no station in start..i works either
            start, tank = i + 1, 0
    return start
# --8<-- [end:gas]


# ---------------------------------------------------------------- 27.x DP foundations

# --8<-- [start:rob-brute]
def rob_brute(houses: list[int]) -> int:
    def best(i: int) -> int:
        """Most money from houses[i:]."""
        if i >= len(houses):
            return 0
        return max(best(i + 1), houses[i] + best(i + 2))  # skip i, or take i and skip i + 1
    return best(0)
# --8<-- [end:rob-brute]


# --8<-- [start:rob-memo]
def rob_memo(houses: list[int]) -> int:
    @lru_cache(maxsize=None)
    def best(i: int) -> int:
        if i >= len(houses):
            return 0
        return max(best(i + 1), houses[i] + best(i + 2))
    return best(0)
# --8<-- [end:rob-memo]


# --8<-- [start:rob-table]
def rob_table(houses: list[int]) -> int:
    n = len(houses)
    best = [0] * (n + 2)  # best[i] = most money from houses[i:]; best[n] = best[n+1] = 0
    for i in range(n - 1, -1, -1):  # fill so best[i+1] and best[i+2] are ready
        best[i] = max(best[i + 1], houses[i] + best[i + 2])
    return best[0]
# --8<-- [end:rob-table]


# --8<-- [start:rob-o1]
def rob(houses: list[int]) -> int:
    next1 = next2 = 0  # best[i + 1] and best[i + 2]
    for money in reversed(houses):
        next1, next2 = max(next1, money + next2), next1
    return next1
# --8<-- [end:rob-o1]


def trace_rob_table(houses: list[int]) -> dict:
    n = len(houses)
    best = [None] * n + [0, 0]
    steps = [{"arrays": {"best": best[:]}, "note": "best[n] = best[n+1] = 0: no houses left."}]
    for i in range(n - 1, -1, -1):
        skip, take = best[i + 1], houses[i] + best[i + 2]
        best[i] = max(skip, take)
        steps.append({"arrays": {"best": best[:]}, "highlight": {"houses": [i], "best": [i]},
                      "pointers": {"i": ["best", i]},
                      "note": f"best[{i}] = max(skip = best[{i + 1}] = {skip}, take = {houses[i]} + best[{i + 2}] "
                              f"= {take}) = {best[i]}."})
    return {"caption": "Fill from the right: each entry needs only the two after it.",
            "arrays": [{"name": "houses", "values": houses}, {"name": "best", "values": best}], "steps": steps}


# --8<-- [start:coin-change]
def fewest_coins(coins: list[int], amount: int) -> int:
    INF = float("inf")
    need = [0] + [INF] * amount  # need[a] = fewest coins that make amount a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and need[a - c] + 1 < need[a]:
                need[a] = need[a - c] + 1  # last coin is c
    return need[amount] if need[amount] != INF else -1
# --8<-- [end:coin-change]


def trace_coins(coins, amount):
    INF = None
    need = [0] + [INF] * amount
    steps = [{"arrays": {"need": need[:]}, "note": "need[0] = 0. Others unknown."}]
    for a in range(1, amount + 1):
        opts = [(need[a - c] + 1, c) for c in coins if c <= a and need[a - c] is not None]
        if opts:
            need[a] = min(opts)[0]
        steps.append({"arrays": {"need": need[:]}, "highlight": {"need": [a]},
                      "note": f"Amount {a}: last coin " + (", ".join(f"{c} gives need[{a - c}] + 1 = {v}"
                                                                     for v, c in sorted(opts, key=lambda t: t[1]))
                                                          if opts else "none fits") +
                              (f". Best {need[a]}." if opts else ". Impossible.")})
    return {"caption": f"Coins {coins}. need[a] = fewest coins summing to a.",
            "arrays": [{"name": "need", "values": need}], "steps": steps}


# --8<-- [start:coin-ways]
def coin_combinations(coins: list[int], amount: int) -> int:
    """Number of ways to make amount; order of coins does not matter."""
    ways = [1] + [0] * amount
    for c in coins:  # coins in the OUTER loop: each combination counted once
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]
# --8<-- [end:coin-ways]


# --8<-- [start:word-break]
def word_break(s: str, words: list[str]) -> bool:
    vocab = set(words)
    ok = [True] + [False] * len(s)  # ok[i]: s[:i] can be split into words
    for i in range(1, len(s) + 1):
        for j in range(i):
            if ok[j] and s[j:i] in vocab:
                ok[i] = True
                break
    return ok[len(s)]
# --8<-- [end:word-break]


# --8<-- [start:decode-ways]
def decode_ways(s: str) -> int:
    """Ways to read a digit string as letters A=1 .. Z=26."""
    ways = [1] + [0] * len(s)  # ways[i]: ways to decode s[:i]
    for i in range(1, len(s) + 1):
        if s[i - 1] != "0":
            ways[i] += ways[i - 1]  # last letter uses one digit
        if i >= 2 and "10" <= s[i - 2:i] <= "26":
            ways[i] += ways[i - 2]  # last letter uses two digits
    return ways[len(s)]
# --8<-- [end:decode-ways]


# ---------------------------------------------------------------- 28.1 2D DP

# --8<-- [start:grid-paths]
def grid_paths(blocked: list[list[int]]) -> int:
    """Paths from top-left to bottom-right moving right or down; 1 marks a blocked cell."""
    rows, cols = len(blocked), len(blocked[0])
    paths = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if blocked[r][c]:
                continue
            if r == 0 and c == 0:
                paths[r][c] = 1
            else:
                from_above = paths[r - 1][c] if r > 0 else 0
                from_left = paths[r][c - 1] if c > 0 else 0
                paths[r][c] = from_above + from_left
    return paths[rows - 1][cols - 1]
# --8<-- [end:grid-paths]


# --8<-- [start:lcs]
def lcs_length(a: str, b: str) -> int:
    """Length of the longest common subsequence."""
    # L[i][j] = LCS of a[:i] and b[:j]; row 0 and column 0 are empty prefixes
    L = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1  # match: extend the LCS of both shorter prefixes
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])  # drop the last char of a or of b
    return L[len(a)][len(b)]
# --8<-- [end:lcs]


def trace_lcs(a: str, b: str) -> dict:
    L = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    show = lambda: {f"{'·' if i == 0 else a[i - 1]} (i={i})": L[i][:] for i in range(len(a) + 1)}
    arrays = [{"name": f"{'·' if i == 0 else a[i - 1]} (i={i})", "values": L[i][:]} for i in range(len(a) + 1)]
    steps = [{"arrays": show(), "note": f"Row 0 and column 0: an empty prefix has LCS 0. Columns are '·' + {b!r}."}]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
                note = f"a[{i - 1}] = b[{j - 1}] = '{a[i - 1]}': diagonal + 1 = {L[i][j]}."
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
                note = f"'{a[i - 1]}' != '{b[j - 1]}': max(above {L[i - 1][j]}, left {L[i][j - 1]}) = {L[i][j]}."
            name = f"{a[i - 1]} (i={i})"
            steps.append({"arrays": show(), "highlight": {name: [j]}, "note": note})
    return {"caption": f"LCS table for {a!r} (rows) and {b!r} (columns). Row and column 0 are empty prefixes.",
            "layout": "table", "columns": ["·"] + list(b), "arrays": arrays, "steps": steps}


# --8<-- [start:edit-distance]
def edit_distance(a: str, b: str) -> int:
    """Fewest inserts, deletes and replacements turning a into b."""
    D = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        D[i][0] = i  # delete everything
    for j in range(len(b) + 1):
        D[0][j] = j  # insert everything
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                D[i][j] = D[i - 1][j - 1]
            else:
                D[i][j] = 1 + min(D[i - 1][j],  # delete a[i-1]
                                  D[i][j - 1],  # insert b[j-1]
                                  D[i - 1][j - 1])  # replace
    return D[len(a)][len(b)]
# --8<-- [end:edit-distance]


# ---------------------------------------------------------------- 28.2 knapsack

# --8<-- [start:knapsack-2d]
def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)
    # best[i][c] = best value using the first i items with capacity c
    best = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            best[i][c] = best[i - 1][c]  # leave item i - 1
            if w <= c:
                best[i][c] = max(best[i][c], v + best[i - 1][c - w])  # take it (once)
    return best[n][capacity]
# --8<-- [end:knapsack-2d]


# --8<-- [start:knapsack-1d]
def knapsack_1d(weights: list[int], values: list[int], capacity: int) -> int:
    best = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):  # downwards: best[c - w] is still the old row
            best[c] = max(best[c], v + best[c - w])
    return best[capacity]


def unbounded_knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    best = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(w, capacity + 1):  # upwards: best[c - w] may already include this item
            best[c] = max(best[c], v + best[c - w])
    return best[capacity]
# --8<-- [end:knapsack-1d]


# --8<-- [start:subset-sum]
def can_partition(nums: list[int]) -> bool:
    """Can nums be split into two groups with equal sums?"""
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    reachable = [True] + [False] * target  # reachable[s]: some subset sums to s
    for x in nums:
        for s in range(target, x - 1, -1):  # each number used at most once
            reachable[s] = reachable[s] or reachable[s - x]
    return reachable[target]
# --8<-- [end:subset-sum]


# ---------------------------------------------------------------- 28.3 LIS

# --8<-- [start:lis-n2]
def lis_quadratic(nums: list[int]) -> int:
    ending = [1] * len(nums)  # ending[i] = longest increasing subsequence ending at i
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                ending[i] = max(ending[i], ending[j] + 1)
    return max(ending, default=0)
# --8<-- [end:lis-n2]


# --8<-- [start:lis-fast]
def lis(nums: list[int]) -> int:
    tails = []  # tails[k] = smallest possible last value of an increasing subsequence of length k + 1
    for x in nums:
        k = bisect_left(tails, x)  # first tail >= x
        if k == len(tails):
            tails.append(x)  # x extends the longest subsequence
        else:
            tails[k] = x  # x is a smaller ending for length k + 1
    return len(tails)
# --8<-- [end:lis-fast]


# ---------------------------------------------------------------- 29.1 advanced DP

# --8<-- [start:stock-cooldown]
def max_profit_cooldown(prices: list[int]) -> int:
    """Unlimited trades, one share at a time, one day of rest after each sale."""
    holding, sold, resting = float("-inf"), float("-inf"), 0  # best profit ending today in each state
    for p in prices:
        holding, sold, resting = (
            max(holding, resting - p),  # keep holding, or buy today (only from resting)
            holding + p,  # sell today
            max(resting, sold),  # rest today (yesterday sold or rested)
        )
    return max(sold, resting, 0)
# --8<-- [end:stock-cooldown]


# --8<-- [start:burst-balloons]
def burst_balloons(nums: list[int]) -> int:
    vals = [1] + nums + [1]
    n = len(vals)
    # best[i][j] = most coins from bursting every balloon strictly between i and j
    best = [[0] * n for _ in range(n)]
    for length in range(2, n):  # shorter intervals first
        for i in range(0, n - length):
            j = i + length
            for k in range(i + 1, j):  # k is the LAST balloon burst between i and j
                best[i][j] = max(best[i][j], best[i][k] + vals[i] * vals[k] * vals[j] + best[k][j])
    return best[0][n - 1]
# --8<-- [end:burst-balloons]


# --8<-- [start:tree-dp]
def rob_tree(root) -> int:
    """No two directly linked houses (parent and child) may both be robbed."""
    def best(node) -> tuple[int, int]:
        """(best if node is robbed, best if node is not robbed) for node's subtree."""
        if node is None:
            return 0, 0
        l_rob, l_skip = best(node.left)
        r_rob, r_skip = best(node.right)
        rob_it = node.val + l_skip + r_skip
        skip_it = max(l_rob, l_skip) + max(r_rob, r_skip)
        return rob_it, skip_it
    return max(best(root))
# --8<-- [end:tree-dp]


# --8<-- [start:bitmask]
def min_assignment_cost(cost: list[list[int]]) -> int:
    """Assign n workers to n jobs, one each, minimising total cost. O(2^n * n)."""
    n = len(cost)
    INF = float("inf")
    best = [INF] * (1 << n)  # best[mask] = cheapest way to fill the jobs in mask with workers 0..popcount-1
    best[0] = 0
    for mask in range(1 << n):
        worker = bin(mask).count("1")  # the next worker to assign
        if worker == n or best[mask] == INF:
            continue
        for job in range(n):
            if not mask & (1 << job):
                new = mask | (1 << job)
                best[new] = min(best[new], best[mask] + cost[worker][job])
    return best[(1 << n) - 1]
# --8<-- [end:bitmask]


TRACES = {
    "rob-table": lambda: trace_rob_table([2, 7, 9, 3, 1]),
    "coin-change": lambda: trace_coins([1, 3, 4], 6),
    "lcs-table": lambda: trace_lcs("ABCB", "BDCAB"),
}
