"""Numbers quoted in the lesson text that aren't covered by another test."""
from functools import lru_cache


def test_uncached_tribonacci_call_counts():  # lesson 14.2
    @lru_cache(maxsize=None)
    def calls(n):  # calls made by the plain recursive tribonacci with base cases 0, 1, 2
        return 1 if n <= 2 else 1 + calls(n - 1) + calls(n - 2) + calls(n - 3)
    assert calls(20) == 128_287
    assert calls(30) > 56_000_000


def test_cheapest_flights_needs_previous_round_copy():  # lesson 24.3
    import json
    from pathlib import Path
    examples = json.loads((Path(__file__).resolve().parents[1] / "data" / "official_examples.json").read_text())["787"]

    def without_copy(n, flights, src, dst, k):
        dist = [float("inf")] * n
        dist[src] = 0
        for _ in range(k + 1):
            for u, v, w in flights:
                dist[v] = min(dist[v], dist[u] + w)
        return -1 if dist[dst] == float("inf") else dist[dst]
    wrong = sum(without_copy(**ex["input"]) != ex["output"] for ex in examples)
    assert (wrong, len(examples)) == (2, 3)


def test_randomized_set_get_random_is_uniform():  # lesson 35.1, LeetCode 380
    import random
    from collections import Counter

    from dsa.worked.l35_1 import RandomizedSet
    s = RandomizedSet(random.Random(380))
    for v in (1, 2, 3, 4):
        s.insert(v)
    s.remove(2)
    counts = Counter(s.get_random() for _ in range(30000))
    assert set(counts) == {1, 3, 4}
    assert all(abs(c / 30000 - 1 / 3) < 0.02 for c in counts.values())
