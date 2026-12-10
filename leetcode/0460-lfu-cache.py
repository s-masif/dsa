"""LeetCode 460. LFU Cache (Hard)
https://leetcode.com/problems/lfu-cache/

Explained in lesson 35.1: https://s-masif.github.io/dsa/extended/design-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import OrderedDict
from collections import defaultdict


class LFUCache:
    """Evict the least frequently used key; ties broken by least recently used."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.value, self.freq = {}, {}
        self.by_freq = defaultdict(OrderedDict)  # frequency -> keys in order of last use
        self.min_freq = 0

    def _touch(self, key: int) -> None:
        f = self.freq[key]
        del self.by_freq[f][key]
        if not self.by_freq[f]:
            del self.by_freq[f]
            if self.min_freq == f:
                self.min_freq = f + 1
        self.freq[key] = f + 1
        self.by_freq[f + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.value:
            return -1
        self._touch(key)
        return self.value[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.value:
            self.value[key] = value
            self._touch(key)
            return
        if len(self.value) == self.capacity:
            old, _ = self.by_freq[self.min_freq].popitem(last=False)
            if not self.by_freq[self.min_freq]:
                del self.by_freq[self.min_freq]
            del self.value[old], self.freq[old]
        self.value[key], self.freq[key] = value, 1
        self.by_freq[1][key] = None
        self.min_freq = 1
