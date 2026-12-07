import heapq
import random
import statistics

from dsa.u19_heaps import MinHeap, RunningMedian, Trie, k_largest, merge_k_sorted, trace_heap_push

rng = random.Random(21)


def test_min_heap_against_sorting():
    for _ in range(300):
        h, ref = MinHeap(), []
        for _ in range(rng.randint(0, 60)):
            if ref and rng.random() < 0.4:
                assert h.pop() == min(ref)
                ref.remove(min(ref))
            else:
                x = rng.randint(-20, 20)
                h.push(x)
                ref.append(x)
            if ref:
                assert h.peek() == min(ref)
            assert len(h) == len(ref)
            a = h.a  # heap property everywhere
            assert all(a[(i - 1) // 2] <= a[i] for i in range(1, len(a)))


def test_patterns():
    for _ in range(500):
        a = [rng.randint(-50, 50) for _ in range(rng.randint(1, 30))]
        k = rng.randint(1, len(a))
        assert sorted(k_largest(a, k)) == sorted(a)[-k:]
        lists = [sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 6))) for _ in range(rng.randint(0, 5))]
        assert merge_k_sorted(lists) == sorted(x for l in lists for x in l)
    rm, seen = RunningMedian(), []
    for _ in range(2000):
        x = rng.randint(-100, 100)
        rm.add(x)
        seen.append(x)
        assert rm.median() == statistics.median(seen)


def test_trie():
    t, words = Trie(), set()
    for _ in range(300):
        w = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
        t.insert(w)
        words.add(w)
    for _ in range(1000):
        q = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
        assert t.search(q) == (q in words)
        assert t.starts_with(q) == any(w.startswith(q) for w in words)


def test_heapq_facts_used_in_lessons():
    h = [5, 1, 4, 2]
    heapq.heapify(h)
    assert h[0] == 1
    assert heapq.nsmallest(2, [5, 1, 4, 2]) == [1, 2]


def test_trace():
    t = trace_heap_push([1, 3, 2, 7, 4, 5, 6, 9], 0)
    final = t["steps"][-1]["arrays"]["heap"]
    assert final[0] == 0 and all(final[(i - 1) // 2] <= final[i] for i in range(1, len(final)))
