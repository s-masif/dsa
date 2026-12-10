"""Lesson 19.2 worked problems: heap patterns."""
import heapq
from collections import Counter, deque

from dsa.u11_linked_lists import ListNode, from_list
from dsa.u19_heaps import RunningMedian
from dsa.worked import lc


# --8<-- [start:lc973]
def k_closest_heap(points: list[list[int]], k: int) -> list[list[int]]:
    heap = []                                   # max-heap (negated distances) of the k closest so far
    for i, (x, y) in enumerate(points):
        heapq.heappush(heap, (-(x * x + y * y), i))
        if len(heap) > k:
            heapq.heappop(heap)                 # drop the farthest of the k + 1
    return [points[i] for _, i in heap]
# --8<-- [end:lc973]


def _closest_ok(answer, points, k):
    def d(p):
        return p[0] ** 2 + p[1] ** 2
    if len(answer) != k or Counter(map(tuple, answer)) - Counter(map(tuple, points)):
        return False
    rest = Counter(map(tuple, points)) - Counter(map(tuple, answer))
    return all(d(q) >= max(map(d, answer)) for q in rest)


lc(973, compare="valid", brute=_closest_ok,
   gen=lambda rng: (lambda pts: {"points": pts, "k": rng.randint(1, len(pts))})(
       [[rng.randint(-5, 5), rng.randint(-5, 5)] for _ in range(rng.randint(1, 9))]))(k_closest_heap)


# --8<-- [start:lc23]
def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]   # i breaks ties: nodes can't be compared
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)        # the smallest front node of all the lists
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))   # its successor becomes that list's front
    return dummy.next
# --8<-- [end:lc23]


def merge_k_from_lists(lists: list[list[int]]) -> list[int]:
    """Test adapter: LeetCode writes the input as a list of lists."""
    head = merge_k_lists([from_list(v) for v in lists])
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


lc(23, brute=lambda lists: sorted(v for lst in lists for v in lst),
   gen=lambda rng: {"lists": [sorted(rng.randint(-9, 9) for _ in range(rng.randint(0, 5)))
                              for _ in range(rng.randint(0, 5))]})(merge_k_from_lists)


# --8<-- [start:lc378]
def kth_smallest_matrix(matrix: list[list[int]], k: int) -> int:
    n = len(matrix)
    heap = [(matrix[r][0], r, 0) for r in range(min(n, k))]   # the front of each row (rows past k can't matter)
    heapq.heapify(heap)
    for _ in range(k - 1):                       # remove the k - 1 smallest values
        _, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]                            # the k-th smallest is now at the top
# --8<-- [end:lc378]


def _gen_sorted_matrix(rng):
    n = rng.randint(1, 5)
    m = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            m[r][c] = max(m[r - 1][c] if r else -9, m[r][c - 1] if c else -9) + rng.randint(0, 3)
    return {"matrix": m, "k": rng.randint(1, n * n)}


lc(378, brute=lambda matrix, k: sorted(v for row in matrix for v in row)[k - 1],
   gen=_gen_sorted_matrix)(kth_smallest_matrix)


# --8<-- [start:lc621]
def least_interval(tasks: list[str], n: int) -> int:
    ready = [-c for c in Counter(tasks).values()]   # max-heap of remaining counts, one per task letter
    heapq.heapify(ready)
    cooling = deque()                               # (time it becomes ready again, negated count)
    time = 0
    while ready or cooling:
        time += 1
        if ready:
            left = heapq.heappop(ready) + 1         # run the task with the most copies left
            if left:
                cooling.append((time + n, left))    # it may run again after n more intervals
        if cooling and cooling[0][0] == time:
            heapq.heappush(ready, cooling.popleft()[1])
    return time
# --8<-- [end:lc621]


def _interval_formula(tasks, n):
    counts = Counter(tasks).values()
    most = max(counts)
    return max(len(tasks), (most - 1) * (n + 1) + sum(c == most for c in counts))


lc(621, brute=_interval_formula,
   gen=lambda rng: {"tasks": [rng.choice("ABCD") for _ in range(rng.randint(1, 12))],
                    "n": rng.randint(0, 4)})(least_interval)


class MedianFinder:
    """LeetCode's method names over the RunningMedian of this lesson."""

    def __init__(self) -> None:
        self.m = RunningMedian()

    def add_num(self, num: int) -> None:
        self.m.add(num)

    def find_median(self) -> float:
        return self.m.median()


class _MedianBrute:
    def __init__(self):
        self.items = []

    def add_num(self, num):
        self.items.append(num)

    def find_median(self):
        s = sorted(self.items)
        mid = len(s) // 2
        return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


def _gen_median_ops(rng):
    ops, args = ["MedianFinder", "addNum"], [[], [rng.randint(-9, 9)]]
    for _ in range(rng.randint(1, 12)):
        if rng.random() < 0.5:
            ops.append("findMedian")
            args.append([])
        else:
            ops.append("addNum")
            args.append([rng.randint(-9, 9)])
    return ops, args


lc(295, compare="design", brute=_MedianBrute, gen=_gen_median_ops)(MedianFinder)



# --8<-- [start:lc1851]
def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    intervals = sorted(intervals)                     # by left end
    answer = [-1] * len(queries)
    heap, i = [], 0                                   # (size, right end) of intervals that have started
    for q, idx in sorted((q, idx) for idx, q in enumerate(queries)):   # answer queries from left to right
        while i < len(intervals) and intervals[i][0] <= q:
            left, right = intervals[i]
            heapq.heappush(heap, (right - left + 1, right))
            i += 1
        while heap and heap[0][1] < q:
            heapq.heappop(heap)                       # ended before q: useless now and for every later query
        if heap:
            answer[idx] = heap[0][0]
    return answer
# --8<-- [end:lc1851]


def _min_interval_brute(intervals, queries):
    return [min([b - a + 1 for a, b in intervals if a <= q <= b] or [-1]) for q in queries]


lc(1851, brute=_min_interval_brute,
   gen=lambda rng: {"intervals": [(lambda a: [a, a + rng.randint(0, 5)])(rng.randint(1, 10)) for _ in range(rng.randint(1, 6))],
                    "queries": [rng.randint(0, 16) for _ in range(rng.randint(1, 6))]})(min_interval)
