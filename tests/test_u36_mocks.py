import random

from dsa.u36_mocks import TimeMap, job_profit, job_profit_brute, longest_run, longest_run_sorting

rng = random.Random(24)


def test_longest_run():
    assert longest_run([100, 4, 200, 1, 3, 2]) == 4 and longest_run([]) == 0
    for _ in range(2000):
        a = [rng.randint(-10, 10) for _ in range(rng.randint(0, 15))]
        s = set(a)
        ref = max([k for x in s for k in range(1, 25) if all(x + d in s for d in range(k))] or [0])
        assert longest_run(a) == longest_run_sorting(a) == ref


def test_time_map():
    for _ in range(300):
        tm, log = TimeMap(), []
        t = 0
        for _ in range(rng.randint(1, 30)):
            if rng.random() < 0.5:
                t += rng.randint(1, 3)
                k, v = rng.choice("ab"), str(rng.random())
                tm.set(k, v, t)
                log.append((k, v, t))
            else:
                k, q = rng.choice("abc"), rng.randint(0, t + 2)
                cands = [(tt, v) for kk, v, tt in log if kk == k and tt <= q]
                assert tm.get(k, q) == (max(cands)[1] if cands else "")


def test_job_profit():
    assert job_profit([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120
    assert job_profit([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150
    for _ in range(1000):
        n = rng.randint(0, 8)
        st = [rng.randint(0, 10) for _ in range(n)]
        en = [s + rng.randint(1, 5) for s in st]
        pr = [rng.randint(1, 20) for _ in range(n)]
        assert job_profit(st, en, pr) == job_profit_brute(st, en, pr)
