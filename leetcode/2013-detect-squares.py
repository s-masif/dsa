"""LeetCode 2013. Detect Squares (Medium)
https://leetcode.com/problems/detect-squares/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter
from collections import defaultdict


class DetectSquares:
    def __init__(self) -> None:
        self.count_at = Counter()                      # (x, y) -> how many copies of that point
        self.on_column = defaultdict(Counter)          # x -> Counter of y values seen at that x

    def add(self, point: list[int]) -> None:
        x, y = point
        self.count_at[(x, y)] += 1
        self.on_column[x][y] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        total = 0
        for y2, k in self.on_column[x].items():        # a point straight above or below fixes the side length
            side = y2 - y
            if side == 0:
                continue                               # zero area doesn't count
            for x2 in (x - side, x + side):            # the square can be on either side of that column
                total += k * self.count_at[(x2, y)] * self.count_at[(x2, y2)]
        return total
