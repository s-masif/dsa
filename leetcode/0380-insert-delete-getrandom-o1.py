"""LeetCode 380. Insert Delete GetRandom O(1) (Medium)
https://leetcode.com/problems/insert-delete-getrandom-o1/

Explained in lesson 35.1: https://s-masif.github.io/dsa/extended/design-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import random


class RandomizedSet:
    def __init__(self, rng=random) -> None:
        self.items = []                            # the values, in a list: random choice by position
        self.where = {}                            # value -> its position in the list
        self.rng = rng

    def insert(self, val: int) -> bool:
        if val in self.where:
            return False
        self.where[val] = len(self.items)
        self.items.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.where:
            return False
        i, last = self.where[val], self.items[-1]
        self.items[i], self.where[last] = last, i  # move the last value into the hole...
        self.items.pop()                           # ...so removing is a pop from the end
        del self.where[val]
        return True

    def get_random(self) -> int:
        return self.rng.choice(self.items)


RandomizedSet.getRandom = RandomizedSet.get_random
