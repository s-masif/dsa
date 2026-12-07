"""Lessons 14.1 and 14.2: recursion, the call stack, recursion trees."""
from functools import lru_cache


# --8<-- [start:sum-list]
def total(nums: list[int], i: int = 0) -> int:
    """Sum of nums[i:]."""
    if i == len(nums):  # base case: nothing left
        return 0
    return nums[i] + total(nums, i + 1)  # one item + the sum of the rest
# --8<-- [end:sum-list]


def trace_total(nums: list[int]) -> dict:
    steps, stack = [], []

    def go(i):
        stack.append(f"total(i={i})")
        steps.append({"arrays": {"call stack": stack[:]}, "highlight": {"nums": [i] if i < len(nums) else []},
                      "note": f"Call total(nums, {i})." + (" Base case: return 0." if i == len(nums) else
                                                           f" Needs nums[{i}] + total(nums, {i + 1}): wait for it.")})
        result = 0 if i == len(nums) else nums[i] + go(i + 1)
        stack.pop()
        if i < len(nums):
            steps.append({"arrays": {"call stack": stack[:] or [None]}, "window": {"nums": [i, len(nums) - 1]},
                          "note": f"total(nums, {i}) returns {nums[i]} + {result - nums[i]} = {result}."})
        return result

    go(0)
    return {"caption": "Each call waits on the stack until the call it made returns.",
            "arrays": [{"name": "nums", "values": nums}, {"name": "call stack", "values": [], "showIndex": False}],
            "steps": steps}


# --8<-- [start:power]
def power(x: float, n: int) -> float:
    """x ** n for integer n >= 0, using O(log n) multiplications."""
    if n == 0:
        return 1
    half = power(x, n // 2)  # solve a problem half the size, once
    return half * half if n % 2 == 0 else half * half * x
# --8<-- [end:power]


# --8<-- [start:reverse-string]
def reversed_string(s: str) -> str:
    if len(s) <= 1:
        return s
    return reversed_string(s[1:]) + s[0]  # note: slicing copies, so this is O(n^2) overall
# --8<-- [end:reverse-string]


# --8<-- [start:fib-naive]
def fib_naive(n: int) -> int:
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)
# --8<-- [end:fib-naive]


def count_fib_calls(n: int) -> int:
    """How many calls fib_naive(n) makes in total."""
    return 1 if n < 2 else 1 + count_fib_calls(n - 1) + count_fib_calls(n - 2)


# --8<-- [start:fib-memo]
@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)
# --8<-- [end:fib-memo]


# --8<-- [start:max-depth]
def nested_depth(item) -> int:
    """Depth of nesting: 5 -> 0, [5] -> 1, [1, [2, [3]]] -> 3."""
    if not isinstance(item, list):
        return 0
    return 1 + max((nested_depth(x) for x in item), default=0)
# --8<-- [end:max-depth]


TRACES = {"recursion-total": lambda: trace_total([4, 1, 3])}
