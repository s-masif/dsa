"""Lesson 19.1 worked problems: heaps and priority queues."""
import heapq

from dsa.worked import lc


# --8<-- [start:lc1046]
def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]          # heapq is a min-heap: store negatives to get the largest first
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)         # heaviest
        x = -heapq.heappop(heap)         # second heaviest
        if y != x:
            heapq.heappush(heap, -(y - x))   # the smashed stone goes back with the difference
    return -heap[0] if heap else 0
# --8<-- [end:lc1046]


def _stones_brute(stones):
    stones = sorted(stones)
    while len(stones) > 1:
        y, x = stones.pop(), stones.pop()
        if y != x:
            stones.append(y - x)
            stones.sort()
    return stones[0] if stones else 0


lc(1046, brute=_stones_brute,
   gen=lambda rng: {"stones": [rng.randint(1, 12) for _ in range(rng.randint(1, 8))]})(last_stone_weight)


# --8<-- [start:lc703]
class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        self.k = k
        self.heap = []                   # the k largest values seen so far; the smallest of them is heap[0]
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)     # drop the smallest: it can't be among the k largest any more
        return self.heap[0]              # the smallest of the k largest is the k-th largest
# --8<-- [end:lc703]


class _KthBrute:
    def __init__(self, k, nums):
        self.k, self.items = k, list(nums)

    def add(self, val):
        self.items.append(val)
        return sorted(self.items, reverse=True)[self.k - 1]


def _gen_stream(rng):
    k = rng.randint(1, 4)
    nums = [rng.randint(-9, 9) for _ in range(rng.randint(k - 1, 6))]
    ops, args = ["KthLargest"], [[k, nums]]
    for _ in range(rng.randint(1, 10)):
        ops.append("add")
        args.append([rng.randint(-9, 9)])
    return ops, args


lc(703, compare="design", brute=_KthBrute, gen=_gen_stream)(KthLargest)
