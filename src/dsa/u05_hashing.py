"""Lessons 5.1 and 5.2: hash maps, sets and counting."""
from collections import Counter, defaultdict


# --8<-- [start:hashmap]
class ChainedHashMap:
    """A tiny hash map: an array of buckets, each a list of (key, value) pairs."""

    def __init__(self, buckets: int = 8) -> None:
        self.buckets = [[] for _ in range(buckets)]
        self.size = 0

    def _bucket(self, key) -> list:
        return self.buckets[hash(key) % len(self.buckets)]

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def put(self, key, value) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # replace existing
                return
        bucket.append((key, value))
        self.size += 1
        if self.size > 2 * len(self.buckets):  # keep buckets short
            self._grow()

    def _grow(self) -> None:
        old = self.buckets
        self.buckets = [[] for _ in range(2 * len(old))]
        for bucket in old:
            for k, v in bucket:
                self._bucket(k).append((k, v))
# --8<-- [end:hashmap]


# --8<-- [start:contains-duplicate]
def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
# --8<-- [end:contains-duplicate]


# --8<-- [start:two-sum-brute]
def two_sum_brute(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
# --8<-- [end:two-sum-brute]


# --8<-- [start:two-sum]
def two_sum(nums: list[int], target: int) -> list[int]:
    index_of = {}  # value -> index where we saw it
    for j, x in enumerate(nums):
        need = target - x
        if need in index_of:
            return [index_of[need], j]
        index_of[x] = j  # store AFTER checking, so x never pairs with itself
    return []
# --8<-- [end:two-sum]


def trace_two_sum(nums: list[int], target: int) -> dict:
    steps, index_of = [], {}
    for j, x in enumerate(nums):
        need = target - x
        found = need in index_of
        note = f"x = {x}, need {target} - {x} = {need}. "
        if found:
            note += f"{need} was seen at index {index_of[need]}: answer [{index_of[need]}, {j}]."
        else:
            note += f"Not seen yet; remember {x} at index {j}."
        hl = [j] + ([index_of[need]] if found else [])
        if not found:
            index_of[x] = j
        steps.append({"pointers": {"j": ["nums", j]}, "highlight": {"nums": hl},
                      "vars": {"target": target, "index_of": str(index_of)}, "note": note})
        if found:
            break
    return {"caption": "One pass: look up the partner, then remember the current value.",
            "arrays": [{"name": "nums", "values": nums}], "steps": steps}


# --8<-- [start:is-anagram]
def is_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)
# --8<-- [end:is-anagram]


# --8<-- [start:group-anagrams]
def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = defaultdict(list)  # signature -> words with that signature
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())
# --8<-- [end:group-anagrams]


# --8<-- [start:top-k]
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    # bucket[c] holds the values that occur exactly c times
    bucket = [[] for _ in range(len(nums) + 1)]
    for value, c in counts.items():
        bucket[c].append(value)
    result = []
    for c in range(len(nums), 0, -1):  # highest counts first
        for value in bucket[c]:
            result.append(value)
            if len(result) == k:
                return result
    return result
# --8<-- [end:top-k]


TRACES = {"two-sum": lambda: trace_two_sum([2, 7, 11, 15, 3, 6], 9)}
