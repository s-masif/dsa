import random

from dsa.u06_two_pointers import find_duplicate
from dsa.u11_linked_lists import (ListNode, cycle_start, delete_all, from_list, has_cycle, merge_sorted, middle,
                                  remove_nth_from_end, reverse, to_list, trace_reverse)

rng = random.Random(14)


def test_build_reverse_delete():
    assert to_list(from_list([])) == [] and reverse(None) is None
    for _ in range(1000):
        a = [rng.randint(0, 4) for _ in range(rng.randint(0, 10))]
        assert to_list(from_list(a)) == a
        assert to_list(reverse(from_list(a))) == a[::-1]
        t = rng.randint(0, 4)
        assert to_list(delete_all(from_list(a), t)) == [x for x in a if x != t]


def test_merge_middle_remove():
    for _ in range(1000):
        a = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 8)))
        b = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 8)))
        assert to_list(merge_sorted(from_list(a), from_list(b))) == sorted(a + b)
        if a:
            assert middle(from_list(a)).val == a[len(a) // 2]
            n = rng.randint(1, len(a))
            expected = a[:len(a) - n] + a[len(a) - n + 1:]
            assert to_list(remove_nth_from_end(from_list(a), n)) == expected
    assert middle(None) is None


def make_cycle(n, pos):
    nodes = [ListNode(i) for i in range(n)]
    for i in range(n - 1):
        nodes[i].next = nodes[i + 1]
    if pos is not None and n:
        nodes[-1].next = nodes[pos]
    return (nodes[0] if n else None), nodes


def test_cycles():
    for n in range(0, 12):
        for pos in [None] + list(range(n)):
            head, nodes = make_cycle(n, pos)
            assert has_cycle(head) == (pos is not None)
            start = cycle_start(head)
            assert (start is None) if pos is None else (start is nodes[pos])


def test_find_duplicate_is_cycle_start():
    for _ in range(1000):
        n = rng.randint(1, 12)
        a = list(range(1, n + 1)) + [rng.randint(1, n)]
        rng.shuffle(a)
        dup = next(v for v in a if a.count(v) > 1)
        assert find_duplicate(a) == dup


def test_trace_reverse():
    t = trace_reverse([1, 2, 3, 4])
    assert t["steps"][-1]["arrays"]["next"] == ["→None", "→1", "→2", "→3"]
