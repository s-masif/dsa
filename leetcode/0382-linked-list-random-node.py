"""LeetCode 382. Linked List Random Node (Medium)
https://leetcode.com/problems/linked-list-random-node/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


import random


class Solution382:
    def __init__(self, head: ListNode, rng=random) -> None:
        self.head, self.rng = head, rng

    def get_random(self) -> int:
        chosen, count, node = None, 0, self.head
        while node:                       # reservoir sampling: keep the k-th node with probability 1/k
            count += 1
            if self.rng.randrange(count) == 0:
                chosen = node.val
            node = node.next
        return chosen


Solution382.getRandom = Solution382.get_random
Solution = Solution382
