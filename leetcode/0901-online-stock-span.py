"""LeetCode 901. Online Stock Span (Medium)
https://leetcode.com/problems/online-stock-span/

Explained in lesson 10.3: https://s-masif.github.io/dsa/core/monotonic-stack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class StockSpanner:
    def __init__(self) -> None:
        self.stack = []               # (price, span) pairs; prices decrease from bottom to top

    def next(self, price: int) -> int:
        span = 1                      # today counts
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]   # absorb a cheaper (or equal) day and everything it already covered
        self.stack.append((price, span))
        return span
