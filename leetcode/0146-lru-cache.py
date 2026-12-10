"""LeetCode 146. LRU Cache (Medium)
https://leetcode.com/problems/lru-cache/

Explained in lesson 35.1: https://s-masif.github.io/dsa/extended/design-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=0, value=0) -> None:
        self.key, self.value = key, value
        self.prev = self.next = None


class LRUCache:
    """Hash map for O(1) lookup + doubly linked list for O(1) reordering."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.nodes = {}
        self.head, self.tail = _Node(), _Node()  # dummies: head.next is oldest, tail.prev newest
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node: _Node) -> None:
        node.prev.next, node.next.prev = node.next, node.prev

    def _append(self, node: _Node) -> None:  # insert just before tail = most recent
        node.prev, node.next = self.tail.prev, self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        node = self.nodes.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._append(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self._unlink(self.nodes[key])
        node = _Node(key, value)
        self.nodes[key] = node
        self._append(node)
        if len(self.nodes) > self.capacity:
            oldest = self.head.next
            self._unlink(oldest)
            del self.nodes[oldest.key]
