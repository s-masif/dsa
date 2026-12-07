"""Lessons 19.1, 19.2 and 20.1: heaps, heap patterns, tries."""
import heapq


# --8<-- [start:min-heap]
class MinHeap:
    """A binary min-heap stored in a list: the children of index i are at 2i + 1 and 2i + 2."""

    def __init__(self) -> None:
        self.a = []

    def push(self, x) -> None:
        self.a.append(x)  # add at the bottom ...
        i = len(self.a) - 1
        while i > 0:  # ... then move it up while it beats its parent
            parent = (i - 1) // 2
            if self.a[i] >= self.a[parent]:
                break
            self.a[i], self.a[parent] = self.a[parent], self.a[i]
            i = parent

    def pop(self):
        """Remove and return the smallest item."""
        a = self.a
        smallest = a[0]
        last = a.pop()
        if a:
            a[0] = last  # move the last item to the root ...
            i = 0
            while True:  # ... then move it down below any smaller child
                left, right = 2 * i + 1, 2 * i + 2
                child = i
                if left < len(a) and a[left] < a[child]:
                    child = left
                if right < len(a) and a[right] < a[child]:
                    child = right
                if child == i:
                    break
                a[i], a[child] = a[child], a[i]
                i = child
        return smallest

    def peek(self):
        return self.a[0]

    def __len__(self) -> int:
        return len(self.a)
# --8<-- [end:min-heap]


def trace_heap_push(start: list, x) -> dict:
    a = start[:] + [x]
    steps = [{"arrays": {"heap": a[:]}, "highlight": {"heap": [len(a) - 1]},
              "note": f"Append {x} at the bottom (index {len(a) - 1})."}]
    i = len(a) - 1
    while i > 0:
        parent = (i - 1) // 2
        if a[i] >= a[parent]:
            steps.append({"arrays": {"heap": a[:]}, "highlight": {"heap": [i, parent]},
                          "note": f"{a[i]} >= its parent {a[parent]}: the heap rule holds. Stop."})
            break
        steps.append({"arrays": {"heap": a[:]}, "highlight": {"heap": [i, parent]},
                      "note": f"{a[i]} < its parent {a[parent]} (index {parent}): swap them."})
        a[i], a[parent] = a[parent], a[i]
        i = parent
    steps.append({"arrays": {"heap": a[:]}, "highlight": {"heap": [i]}, "note": f"{x} is now at index {i}."})
    return {"caption": "Push: add at the end, then sift up. Parent of index i is (i - 1) // 2.",
            "arrays": [{"name": "heap", "values": a}], "steps": steps}


# --8<-- [start:top-k]
def k_largest(nums: list[int], k: int) -> list[int]:
    """The k largest values, in any order, using a min-heap of size k: O(n log k)."""
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)  # drop the smallest of the k + 1 candidates
    return heap
# --8<-- [end:top-k]


# --8<-- [start:merge-k]
def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]  # (value, which list, position)
    heapq.heapify(heap)
    out = []
    while heap:
        value, i, j = heapq.heappop(heap)
        out.append(value)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))  # next item from the same list
    return out
# --8<-- [end:merge-k]


# --8<-- [start:median]
class RunningMedian:
    """Median of all numbers added so far, with O(log n) add and O(1) median."""

    def __init__(self) -> None:
        self.low = []  # max-heap (values negated) holding the smaller half
        self.high = []  # min-heap holding the larger half

    def add(self, x: int) -> None:
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))  # largest of low moves to high
        if len(self.high) > len(self.low):  # keep low the same size or one larger
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self) -> float:
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2
# --8<-- [end:median]


# --8<-- [start:trie]
class Trie:
    def __init__(self) -> None:
        self.root = {}  # each node is a dict: character -> child node

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})  # follow the edge, creating it if missing
        node["$"] = True  # marks "a word ends here"

    def _walk(self, text: str):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "$" in node

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
# --8<-- [end:trie]


TRACES = {"heap-push": lambda: trace_heap_push([1, 3, 2, 7, 4, 5, 6, 9], 0)}
