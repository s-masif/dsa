"""Lesson 10.3 worked problems: monotonic stack."""
from dsa.u10_stacks import largest_rectangle
from dsa.worked import lc


def _warmer_brute(temperatures):
    n = len(temperatures)
    return [next((j - i for j in range(i + 1, n) if temperatures[j] > temperatures[i]), 0) for i in range(n)]


# --8<-- [start:lc739]
def daily_temperatures(temperatures: list[int]) -> list[int]:
    wait = [0] * len(temperatures)
    stack = []                        # days still waiting for a warmer day; their temperatures decrease
    for today, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            day = stack.pop()
            wait[day] = today - day   # today is the first warmer day after `day`
        stack.append(today)
    return wait                       # days left on the stack keep their 0: no warmer day came
# --8<-- [end:lc739]


lc(739, brute=_warmer_brute,
   gen=lambda rng: {"temperatures": [rng.randint(30, 36) for _ in range(rng.randint(1, 12))]})(daily_temperatures)


def _circular_brute(nums):
    n = len(nums)
    return [next((nums[(i + s) % n] for s in range(1, n) if nums[(i + s) % n] > nums[i]), -1) for i in range(n)]


# --8<-- [start:lc503]
def next_greater_elements(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [-1] * n
    stack = []                        # indices still waiting for a larger value
    for step in range(2 * n):         # walk round the circle twice
        i = step % n
        while stack and nums[stack[-1]] < nums[i]:
            answer[stack.pop()] = nums[i]
        if step < n:
            stack.append(i)           # each index waits only once; the second lap only answers
    return answer
# --8<-- [end:lc503]


lc(503, brute=_circular_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 5) for _ in range(rng.randint(1, 10))]})(next_greater_elements)


# --8<-- [start:lc901]
class StockSpanner:
    def __init__(self) -> None:
        self.stack = []               # (price, span) pairs; prices decrease from bottom to top

    def next(self, price: int) -> int:
        span = 1                      # today counts
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]   # absorb a cheaper (or equal) day and everything it already covered
        self.stack.append((price, span))
        return span
# --8<-- [end:lc901]


class _SpannerBrute:
    def __init__(self):
        self.prices = []

    def next(self, price):
        self.prices.append(price)
        span = 0
        for p in reversed(self.prices):
            if p > price:
                break
            span += 1
        return span


def _gen_prices(rng):
    ops, args = ["StockSpanner"], [[]]
    for _ in range(rng.randint(1, 15)):
        ops.append("next")
        args.append([rng.randint(1, 8)])
    return ops, args


lc(901, compare="design", brute=_SpannerBrute, gen=_gen_prices)(StockSpanner)


def _histogram_brute(heights):
    return max(min(heights[i:j + 1]) * (j - i + 1) for i in range(len(heights)) for j in range(i, len(heights)))


lc(84, brute=_histogram_brute,
   gen=lambda rng: {"heights": [rng.randint(0, 6) for _ in range(rng.randint(1, 10))]})(largest_rectangle)
