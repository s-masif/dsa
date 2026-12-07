import random

from dsa.u14_recursion import (count_fib_calls, fib_memo, fib_naive, nested_depth, power, reversed_string, total,
                               trace_total)

rng = random.Random(17)


def test_total_power_reverse():
    assert total([]) == 0
    for _ in range(500):
        a = [rng.randint(-9, 9) for _ in range(rng.randint(0, 20))]
        assert total(a) == sum(a)
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 10)))
        assert reversed_string(s) == s[::-1]
    for x in (2, 3, -2, 0.5):
        for n in range(0, 30):
            assert abs(power(x, n) - x ** n) <= 1e-9 * max(1, abs(x ** n))


def test_fib_and_call_counts():
    for n in range(0, 25):
        assert fib_naive(n) == fib_memo(n)
        # calls(n) = 2 * fib(n + 1) - 1   (stated in lesson 14.2)
        assert count_fib_calls(n) == 2 * fib_memo(n + 1) - 1
    assert count_fib_calls(30) == 2_692_537
    assert fib_memo(90) == 2880067194370816120


def test_nested_depth():
    assert nested_depth(5) == 0 and nested_depth([]) == 1 and nested_depth([5]) == 1
    assert nested_depth([1, [2, [3]]]) == 3


def test_trace():
    t = trace_total([4, 1, 3])
    assert t["steps"][-1]["note"] == "total(nums, 0) returns 4 + 4 = 8."
