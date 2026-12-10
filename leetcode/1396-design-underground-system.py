"""LeetCode 1396. Design Underground System (Medium)
https://leetcode.com/problems/design-underground-system/

Explained in lesson 35.1: https://s-masif.github.io/dsa/extended/design-problems/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class UndergroundSystem:
    def __init__(self) -> None:
        self.inside = {}                           # customer id -> (start station, time)
        self.trips = {}                            # (start, end) -> [total time, number of trips]

    def check_in(self, id: int, stationName: str, t: int) -> None:  # noqa: A002, N803
        self.inside[id] = (stationName, t)

    def check_out(self, id: int, stationName: str, t: int) -> None:  # noqa: A002, N803
        start, t0 = self.inside.pop(id)
        totals = self.trips.setdefault((start, stationName), [0, 0])
        totals[0] += t - t0
        totals[1] += 1

    def get_average_time(self, startStation: str, endStation: str) -> float:  # noqa: N803
        total, count = self.trips[(startStation, endStation)]
        return total / count


UndergroundSystem.checkIn = UndergroundSystem.check_in
UndergroundSystem.checkOut = UndergroundSystem.check_out
UndergroundSystem.getAverageTime = UndergroundSystem.get_average_time
