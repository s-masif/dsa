import random

from dsa.u00_routine import max_profit, max_profit_brute, trace_max_profit


def test_examples():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0


def test_edges():
    for f in (max_profit, max_profit_brute):
        assert f([]) == 0
        assert f([5]) == 0
        assert f([3, 3, 3]) == 0
        assert f([1, 2]) == 1


def test_random_against_brute():
    rng = random.Random(1)
    for _ in range(3000):
        prices = [rng.randint(0, 50) for _ in range(rng.randint(0, 25))]
        assert max_profit(prices) == max_profit_brute(prices)


def test_trace_agrees():
    prices = [7, 1, 5, 3, 6, 4]
    t = trace_max_profit(prices)
    assert t["steps"][-1]["vars"]["best"] == max_profit(prices)
    assert len(t["steps"]) == len(prices)
