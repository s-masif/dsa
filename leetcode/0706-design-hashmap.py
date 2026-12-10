"""LeetCode 706. Design HashMap (Easy)
https://leetcode.com/problems/design-hashmap/

Explained in lesson 35.1: https://s-masif.github.io/dsa/extended/design-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class MyHashMap:
    def __init__(self) -> None:
        self.buckets = [[] for _ in range(1024)]   # separate chaining, as in lesson 5.1

    def _bucket(self, key: int) -> list:
        return self.buckets[key % len(self.buckets)]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value                    # existing key: overwrite
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = bucket[-1]             # swap with the last pair and pop: O(1) removal
                bucket.pop()
                return
