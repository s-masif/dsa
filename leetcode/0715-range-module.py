"""LeetCode 715. Range Module (Hard)
https://leetcode.com/problems/range-module/

Explained in lesson 32.2: https://s-masif.github.io/dsa/extended/lazy-segment-tree/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class _Node:
    __slots__ = ("lo", "hi", "left", "right", "max", "min", "set_to", "add")

    def __init__(self, lo: int, hi: int) -> None:
        self.lo, self.hi = lo, hi            # this node covers positions lo..hi (inclusive)
        self.left = self.right = None        # children are made only when first needed
        self.max = self.min = 0              # every position starts at 0
        self.set_to, self.add = None, 0      # the lazy tag: "set everything to set_to, then add `add`"


class LazyTree:
    """Positions lo..hi, all 0 at the start. Range set, range add, range max and range min, each O(log(hi - lo))."""

    def __init__(self, lo: int, hi: int) -> None:
        self.root = _Node(lo, hi)

    @staticmethod
    def _apply(node: _Node, set_to, add: int) -> None:
        """Change a whole node's range at once, and remember the change for its children."""
        if set_to is not None:
            node.max = node.min = set_to
            node.set_to, node.add = set_to, 0    # a set wipes out any older pending add
        if add:
            node.max += add
            node.min += add
            node.add += add

    def _push(self, node: _Node) -> None:
        """Hand the node's pending tag down to its two children (making them if needed)."""
        if node.left is None:
            mid = (node.lo + node.hi) // 2
            node.left, node.right = _Node(node.lo, mid), _Node(mid + 1, node.hi)
        for child in (node.left, node.right):
            self._apply(child, node.set_to, node.add)
        node.set_to, node.add = None, 0

    def update(self, l: int, r: int, set_to=None, add: int = 0, node: _Node | None = None) -> None:
        node = node or self.root
        if r < node.lo or node.hi < l:
            return                               # no overlap
        if l <= node.lo and node.hi <= r:
            self._apply(node, set_to, add)       # fully covered: stop here, children catch up later
            return
        self._push(node)
        self.update(l, r, set_to, add, node.left)
        self.update(l, r, set_to, add, node.right)
        node.max = max(node.left.max, node.right.max)
        node.min = min(node.left.min, node.right.min)

    def query(self, l: int, r: int, kind: str = "max", node: _Node | None = None) -> int:
        node = node or self.root
        if r < node.lo or node.hi < l:
            return float("-inf") if kind == "max" else float("inf")
        if (l <= node.lo and node.hi <= r) or node.left is None:
            # covered, or never split: a node without children holds one value across its whole range
            return node.max if kind == "max" else node.min
        self._push(node)
        pick = max if kind == "max" else min
        return pick(self.query(l, r, kind, node.left), self.query(l, r, kind, node.right))


class RangeModule:
    def __init__(self) -> None:
        self.tree = LazyTree(1, 10**9)           # 1 = tracked, 0 = not tracked

    def add_range(self, left: int, right: int) -> None:
        self.tree.update(left, right - 1, set_to=1)    # half-open [left, right)

    def query_range(self, left: int, right: int) -> bool:
        return self.tree.query(left, right - 1, "min") == 1   # tracked everywhere = the minimum is 1

    def remove_range(self, left: int, right: int) -> None:
        self.tree.update(left, right - 1, set_to=0)


RangeModule.addRange = RangeModule.add_range
RangeModule.queryRange = RangeModule.query_range
RangeModule.removeRange = RangeModule.remove_range
