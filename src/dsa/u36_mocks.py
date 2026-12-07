"""Lesson 36.4: code from the mock interview walkthroughs."""
from bisect import bisect_right
from collections import defaultdict


# --8<-- [start:consecutive-sort]
def longest_run_sorting(nums: list[int]) -> int:
    best = run = 0
    prev = None
    for x in sorted(set(nums)):
        run = run + 1 if prev is not None and x == prev + 1 else 1
        best = max(best, run)
        prev = x
    return best
# --8<-- [end:consecutive-sort]


# --8<-- [start:consecutive-set]
def longest_run(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 in values:
            continue  # x is not the start of a run; its run is counted from the start
        length = 1
        while x + length in values:
            length += 1
        best = max(best, length)
    return best
# --8<-- [end:consecutive-set]


# --8<-- [start:time-map]
class TimeMap:
    def __init__(self) -> None:
        self.times = defaultdict(list)  # key -> timestamps, increasing
        self.values = defaultdict(list)  # key -> values, same order

    def set(self, key: str, value: str, timestamp: int) -> None:
        # the problem guarantees timestamps for set() strictly increase
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        i = bisect_right(self.times[key], timestamp)  # first time > timestamp
        return self.values[key][i - 1] if i > 0 else ""
# --8<-- [end:time-map]


# --8<-- [start:jobs-brute]
def job_profit_brute(start: list[int], end: list[int], profit: list[int]) -> int:
    jobs = sorted(zip(start, end, profit))

    def best(i: int, free_from: int) -> int:
        if i == len(jobs):
            return 0
        s, e, p = jobs[i]
        skip = best(i + 1, free_from)
        take = p + best(i + 1, e) if s >= free_from else 0
        return max(skip, take)

    return best(0, 0)
# --8<-- [end:jobs-brute]


# --8<-- [start:jobs]
def job_profit(start: list[int], end: list[int], profit: list[int]) -> int:
    jobs = sorted(zip(end, start, profit))  # by end time
    ends = [e for e, _, _ in jobs]
    best = [0] * (len(jobs) + 1)  # best[i] = max profit using the first i jobs (by end time)
    for i, (e, s, p) in enumerate(jobs, start=1):
        k = bisect_right(ends, s, 0, i - 1)  # jobs ending at or before s: the first k
        best[i] = max(best[i - 1], best[k] + p)  # skip job i, or take it after a compatible prefix
    return best[len(jobs)]
# --8<-- [end:jobs]
