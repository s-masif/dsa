import itertools
import random

from dsa.u10_stacks import (MinStack, QueueWithTwoStacks, days_until_warmer, eval_rpn, largest_rectangle,
                            next_greater, trace_brackets, trace_next_greater, trace_window_max, valid_brackets,
                            window_maximums)

rng = random.Random(13)


def brute_valid(s):
    prev = None
    while prev != s:
        prev, s = s, s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""


def test_valid_brackets():
    assert valid_brackets("()[]{}") and valid_brackets("{[]}") and valid_brackets("")
    assert not valid_brackets("(]") and not valid_brackets("([)]") and not valid_brackets("(") and not valid_brackets("]")
    for _ in range(3000):
        s = "".join(rng.choice("()[]{}") for _ in range(rng.randint(0, 10)))
        assert valid_brackets(s) == brute_valid(s)


def test_rpn():
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    assert eval_rpn(["-7", "2", "/"]) == -3  # truncates toward zero (floor would give -4)


def test_min_stack_and_queue():
    ms, ref = MinStack(), []
    q, qref = QueueWithTwoStacks(), []
    for _ in range(5000):
        if ref and rng.random() < 0.4:
            ms.pop()
            ref.pop()
        else:
            x = rng.randint(-20, 20)
            ms.push(x)
            ref.append(x)
        if ref:
            assert ms.top() == ref[-1] and ms.get_min() == min(ref)
        if qref and rng.random() < 0.4:
            assert q.peek() == qref[0]
            assert q.pop() == qref.pop(0)
        else:
            x = rng.random()
            q.push(x)
            qref.append(x)
        assert q.empty() == (not qref)


def brute_next_greater(a):
    return [next((a[j] for j in range(i + 1, len(a)) if a[j] > a[i]), -1) for i in range(len(a))]


def test_monotonic_stack():
    assert next_greater([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert largest_rectangle([2, 1, 5, 6, 2, 3]) == 10 and largest_rectangle([2, 4]) == 4
    assert largest_rectangle([]) == 0
    for _ in range(2000):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 12))]
        assert next_greater(a) == brute_next_greater(a)
        assert days_until_warmer(a) == [next((j - i for j in range(i + 1, len(a)) if a[j] > a[i]), 0)
                                        for i in range(len(a))]
        ref = max([min(a[i:j]) * (j - i) for i, j in itertools.combinations(range(len(a) + 1), 2)] or [0])
        assert largest_rectangle(a) == ref


def test_window_max():
    assert window_maximums([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert window_maximums([4], 1) == [4]
    for _ in range(2000):
        a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 14))]
        k = rng.randint(1, len(a))
        assert window_maximums(a, k) == [max(a[i:i + k]) for i in range(len(a) - k + 1)]


def test_traces():
    assert trace_brackets("{[()()]}")["steps"][-1]["note"].startswith("End: the stack is empty")
    t = trace_next_greater([2, 1, 2, 4, 3, 1, 5])
    assert t["steps"][-1]["arrays"]["answer"] == next_greater([2, 1, 2, 4, 3, 1, 5])
    w = trace_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3)
    assert w["steps"][-1]["note"].endswith("Window maximum = 7.")
