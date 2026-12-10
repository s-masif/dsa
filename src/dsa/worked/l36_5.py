"""Lesson 36.5: more timed mock interviews. Each solution is tested like every worked problem."""
import heapq
import itertools
from collections import deque
from fractions import Fraction

from dsa.u17_trees import TreeNode
from dsa.worked import lc
from dsa.worked._trees import random_tree


# --8<-- [start:lc3]
def length_of_longest_substring(s: str) -> int:
    last_seen = {}                     # character -> the last index where it appeared
    best = left = 0
    for right, ch in enumerate(s):
        if last_seen.get(ch, -1) >= left:
            left = last_seen[ch] + 1   # jump past the earlier copy, so the window has no repeats again
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
# --8<-- [end:lc3]


def _longest_unique_brute(s):
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if len(set(s[i:j])) == j - i), default=0)


lc(3, brute=_longest_unique_brute,
   gen=lambda rng: {"s": "".join(rng.choice("abc d") for _ in range(rng.randint(0, 12)))})(length_of_longest_substring)


# --8<-- [start:lc853]
def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    cars = sorted(zip(position, speed), reverse=True)    # closest to the target first
    fleets, slowest_ahead = 0, Fraction(0)
    for p, s in cars:
        arrival = Fraction(target - p, s)               # exact: no rounding when two times are equal
        if arrival > slowest_ahead:                     # can't catch the fleet ahead: a new fleet
            fleets += 1
            slowest_ahead = arrival
        # otherwise it catches up by the target and joins that fleet, arriving at its time
    return fleets
# --8<-- [end:lc853]


def _fleet_brute(target, position, speed):
    # a car really arrives at the latest solo time among itself and every car ahead of it
    times = [max(Fraction(target - q, t) for q, t in zip(position, speed) if q >= p) for p in position]
    return len(set(times))


def _gen_fleet(rng):
    target = rng.randint(2, 20)
    n = rng.randint(1, min(8, target))
    return {"target": target, "position": rng.sample(range(target), n), "speed": [rng.randint(1, 5) for _ in range(n)]}


lc(853, brute=_fleet_brute, gen=_gen_fleet)(car_fleet)


# --8<-- [start:lc4]
def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)   # binary-search the shorter one
    m, n = len(a), len(b)
    half = (m + n + 1) // 2                  # how many items go in the left half altogether
    lo, hi = 0, m
    while True:
        i = (lo + hi) // 2                   # take i items from a and half - i from b for the left half
        j = half - i
        a_left = a[i - 1] if i > 0 else float("-inf")
        a_right = a[i] if i < m else float("inf")
        b_left = b[j - 1] if j > 0 else float("-inf")
        b_right = b[j] if j < n else float("inf")
        if a_left > b_right:
            hi = i - 1                       # took too many from a
        elif b_left > a_right:
            lo = i + 1                       # took too few from a
        else:                                # every left item <= every right item: a valid split
            if (m + n) % 2:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
# --8<-- [end:lc4]


def _median_brute(nums1, nums2):
    v = sorted(nums1 + nums2)
    k = len(v)
    return float(v[k // 2]) if k % 2 else (v[k // 2 - 1] + v[k // 2]) / 2


def _gen_median(rng):
    m, n = rng.randint(0, 6), rng.randint(0, 6)
    if m + n == 0:
        n = 1
    return {"nums1": sorted(rng.randint(-9, 9) for _ in range(m)), "nums2": sorted(rng.randint(-9, 9) for _ in range(n))}


lc(4, compare="float", brute=_median_brute, gen=_gen_median)(find_median_sorted_arrays)


# --8<-- [start:lc355]
class Twitter:
    def __init__(self) -> None:
        self.clock = 0
        self.tweets = {}                     # user -> list of (time, tweet id), oldest first
        self.following = {}                  # user -> set of users they follow

    def post_tweet(self, userId: int, tweetId: int) -> None:  # noqa: N803 (LeetCode's names)
        self.clock += 1
        self.tweets.setdefault(userId, []).append((self.clock, tweetId))

    def get_news_feed(self, userId: int) -> list[int]:  # noqa: N803
        users = self.following.get(userId, set()) | {userId}
        heap = []                            # one entry per user: their newest tweet not yet taken
        for u in users:
            mine = self.tweets.get(u, [])
            if mine:
                t, tid = mine[-1]
                heap.append((-t, tid, u, len(mine) - 1))
        heapq.heapify(heap)
        feed = []
        while heap and len(feed) < 10:       # k-way merge (lesson 19.2), stopping after 10
            _, tid, u, i = heapq.heappop(heap)
            feed.append(tid)
            if i > 0:
                t, nxt = self.tweets[u][i - 1]
                heapq.heappush(heap, (-t, nxt, u, i - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:  # noqa: N803
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:  # noqa: N803
        self.following.get(followerId, set()).discard(followeeId)
# --8<-- [end:lc355]


class _TwitterBrute:
    def __init__(self):
        self.log, self.edges = [], set()

    def post_tweet(self, userId, tweetId):  # noqa: N803
        self.log.append((userId, tweetId))

    def get_news_feed(self, userId):  # noqa: N803
        return [tid for u, tid in reversed(self.log) if u == userId or (userId, u) in self.edges][:10]

    def follow(self, followerId, followeeId):  # noqa: N803
        self.edges.add((followerId, followeeId))

    def unfollow(self, followerId, followeeId):  # noqa: N803
        self.edges.discard((followerId, followeeId))


def _gen_twitter(rng):
    ops, args, next_id = ["Twitter"], [[]], 1
    for _ in range(rng.randint(1, 40)):
        op = rng.choice(["postTweet", "postTweet", "getNewsFeed", "follow", "unfollow"])
        if op == "postTweet":
            args.append([rng.randint(1, 3), next_id])
            next_id += 1
        elif op == "getNewsFeed":
            args.append([rng.randint(1, 3)])
        else:
            a, b = rng.sample([1, 2, 3], 2)          # LeetCode: a user never follows themselves
            args.append([a, b])
        ops.append(op)
    return ops, args


lc(355, compare="design", brute=_TwitterBrute, gen=_gen_twitter)(Twitter)


# --8<-- [start:lc785]
def is_bipartite(graph: list[list[int]]) -> bool:
    color = [-1] * len(graph)                # -1 = not reached yet; otherwise side 0 or side 1
    for start in range(len(graph)):          # the graph may be in several pieces
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]  # neighbours go on the other side
                    queue.append(v)
                elif color[v] == color[u]:
                    return False             # an edge inside one side: impossible
    return True
# --8<-- [end:lc785]


def _bipartite_brute(graph):
    import networkx as nx
    g = nx.Graph()
    g.add_nodes_from(range(len(graph)))
    g.add_edges_from((u, v) for u, vs in enumerate(graph) for v in vs)
    return nx.is_bipartite(g)


def _gen_graph(rng):
    n = rng.randint(1, 8)
    edges = {(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < 0.3}
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return {"graph": graph}


lc(785, brute=_bipartite_brute, gen=_gen_graph)(is_bipartite)


# --8<-- [start:lc1293]
def shortest_path_with_eliminations(grid: list[list[int]], k: int) -> int:
    rows, cols = len(grid), len(grid[0])
    if k >= rows + cols - 3:
        return rows + cols - 2               # enough removals to walk the plain staircase path
    start = (0, 0, k)                        # state: cell plus removals still available
    seen, queue, steps = {start}, deque([start]), 0
    while queue:
        for _ in range(len(queue)):          # one BFS level = one more step
            r, c, left = queue.popleft()
            if (r, c) == (rows - 1, cols - 1):
                return steps
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols:
                    state = (nr, nc, left - grid[nr][nc])     # stepping onto a 1 uses a removal
                    if state[2] >= 0 and state not in seen:
                        seen.add(state)
                        queue.append(state)
        steps += 1
    return -1
# --8<-- [end:lc1293]


def _eliminations_brute(grid, k):
    rows, cols = len(grid), len(grid[0])
    walls = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 1]
    best = -1
    for size in range(min(k, len(walls)) + 1):
        for removed in itertools.combinations(walls, size):       # try every set of removals, then plain BFS
            blocked = set(walls) - set(removed)
            dist = {(0, 0): 0}
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in blocked and (nr, nc) not in dist:
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        q.append((nr, nc))
            d = dist.get((rows - 1, cols - 1))
            if d is not None and (best == -1 or d < best):
                best = d
    return best


def _gen_obstacles(rng):
    rows, cols = rng.randint(1, 4), rng.randint(1, 4)
    grid = [[int(rng.random() < 0.4) for _ in range(cols)] for _ in range(rows)]
    grid[0][0] = grid[-1][-1] = 0                # LeetCode: start and end are empty
    return {"grid": grid, "k": rng.randint(1, 3)}


lc(1293, brute=_eliminations_brute, gen=_gen_obstacles)(shortest_path_with_eliminations)


# --8<-- [start:lc221]
def maximal_square(matrix: list[list[str]]) -> int:
    rows, cols = len(matrix), len(matrix[0])
    side = [[0] * (cols + 1) for _ in range(rows + 1)]   # side[r+1][c+1]: largest all-'1' square ending at (r, c)
    best = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == "1":
                # limited by the squares ending above, to the left, and diagonally up-left
                side[r + 1][c + 1] = 1 + min(side[r][c + 1], side[r + 1][c], side[r][c])
                best = max(best, side[r + 1][c + 1])
    return best * best
# --8<-- [end:lc221]


def _square_brute(matrix):
    rows, cols, best = len(matrix), len(matrix[0]), 0
    for r in range(rows):
        for c in range(cols):
            for s in range(1, min(rows - r, cols - c) + 1):
                if all(matrix[r + i][c + j] == "1" for i in range(s) for j in range(s)):
                    best = max(best, s * s)
    return best


lc(221, brute=_square_brute,
   gen=lambda rng: (lambda r, c: {"matrix": [[rng.choice("011") for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(maximal_square)


# --8<-- [start:lc135]
def candy(ratings: list[int]) -> int:
    n = len(ratings)
    give = [1] * n
    for i in range(1, n):                    # left to right: beat the left neighbour if rated higher
        if ratings[i] > ratings[i - 1]:
            give[i] = give[i - 1] + 1
    for i in range(n - 2, -1, -1):           # right to left: beat the right neighbour too, keeping the first rule
        if ratings[i] > ratings[i + 1]:
            give[i] = max(give[i], give[i + 1] + 1)
    return sum(give)
# --8<-- [end:lc135]


def _candy_brute(ratings):
    give = [1] * len(ratings)                # raise only what's forced, until nothing changes: the least valid amounts
    changed = True
    while changed:
        changed = False
        for i in range(len(ratings)):
            for j in (i - 1, i + 1):
                if 0 <= j < len(ratings) and ratings[i] > ratings[j] and give[i] <= give[j]:
                    give[i] = give[j] + 1
                    changed = True
    return sum(give)


lc(135, brute=_candy_brute,
   gen=lambda rng: {"ratings": [rng.randint(0, 4) for _ in range(rng.randint(1, 10))]})(candy)


# --8<-- [start:lc698]
def can_partition_k_subsets(nums: list[int], k: int) -> bool:
    total = sum(nums)
    if total % k:
        return False
    goal = total // k
    nums = sorted(nums, reverse=True)        # big numbers first: dead ends show up sooner
    if nums[0] > goal:
        return False
    buckets = [0] * k

    def place(i: int) -> bool:
        if i == len(nums):
            return True                      # every number placed, no bucket over the goal: all equal the goal
        tried = set()
        for b in range(k):
            if buckets[b] + nums[i] > goal or buckets[b] in tried:
                continue                     # too full, or same as a bucket already tried: same outcome
            tried.add(buckets[b])
            buckets[b] += nums[i]
            if place(i + 1):
                return True
            buckets[b] -= nums[i]
        return False
    return place(0)
# --8<-- [end:lc698]


def _k_subsets_brute(nums, k):
    total = sum(nums)
    if total % k:
        return False
    for assignment in itertools.product(range(k), repeat=len(nums)):
        sums = [0] * k
        for x, b in zip(nums, assignment):
            sums[b] += x
        if len(set(sums)) == 1:
            return True
    return False


lc(698, brute=_k_subsets_brute,
   gen=lambda rng: {"nums": [rng.randint(1, 6) for _ in range(rng.randint(1, 7))], "k": rng.randint(1, 3)})(can_partition_k_subsets)


# --8<-- [start:lc662]
def width_of_binary_tree(root: TreeNode | None) -> int:
    best = 0
    level = [(root, 0)] if root else []      # (node, its position if the level were full)
    while level:
        best = max(best, level[-1][1] - level[0][1] + 1)
        first = level[0][1]                  # renumber from 0 on each level so the numbers stay small
        nxt = []
        for node, pos in level:
            pos -= first
            if node.left:
                nxt.append((node.left, 2 * pos))
            if node.right:
                nxt.append((node.right, 2 * pos + 1))
        level = nxt
    return best
# --8<-- [end:lc662]


def _width_brute(root):
    best, level = 0, [root] if root else []
    while any(level):                        # keep None placeholders, exactly as a full tree would have them
        real = [i for i, node in enumerate(level) if node]
        best = max(best, real[-1] - real[0] + 1)
        level = [child for node in level for child in ((node.left, node.right) if node else (None, None))]
    return best


lc(662, args={"root": "tree"}, brute=_width_brute,
   gen=lambda rng: {"root": random_tree(rng, 10) or [1]})(width_of_binary_tree)


# --8<-- [start:lc523]
def check_subarray_sum(nums: list[int], k: int) -> bool:
    first_at = {0: -1}                       # remainder of a prefix sum -> earliest index where it appeared
    running = 0
    for i, x in enumerate(nums):
        running = (running + x) % k
        if running in first_at:
            if i - first_at[running] >= 2:   # same remainder twice: the part between sums to a multiple of k
                return True
        else:
            first_at[running] = i            # keep only the earliest, to make the subarray as long as possible
    return False
# --8<-- [end:lc523]


def _multiple_brute(nums, k):
    return any(sum(nums[i:j]) % k == 0 for i in range(len(nums)) for j in range(i + 2, len(nums) + 1))


lc(523, brute=_multiple_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 8))], "k": rng.randint(1, 10)})(check_subarray_sum)


# --8<-- [start:lc1048]
def longest_str_chain(words: list[str]) -> int:
    chain = {}                               # word -> longest chain ending with that word
    for w in sorted(words, key=len):         # shorter words first, so predecessors are already done
        chain[w] = 1 + max((chain.get(w[:i] + w[i + 1:], 0) for i in range(len(w))), default=0)
    return max(chain.values())
# --8<-- [end:lc1048]


def _chain_brute(words):
    words = list(set(words))

    def is_pred(a, b):
        return len(b) == len(a) + 1 and any(b[:i] + b[i + 1:] == a for i in range(len(b)))

    def longest_from(w):                     # plain search over every chain, no memo
        return 1 + max((longest_from(v) for v in words if is_pred(w, v)), default=0)
    return max(longest_from(w) for w in words)


lc(1048, brute=_chain_brute,
   gen=lambda rng: {"words": ["".join(rng.choice("ab") for _ in range(rng.randint(1, 4))) for _ in range(rng.randint(1, 8))]}
   )(longest_str_chain)
