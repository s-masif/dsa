"""LeetCode 1094. Car Pooling (Medium)
https://leetcode.com/problems/car-pooling/

Explained in lesson 8.3: https://s-masif.github.io/dsa/core/difference-arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def car_pooling(trips: list[list[int]], capacity: int) -> bool:
    last = max(to for _, _, to in trips)
    diff = [0] * (last + 1)
    for people, start, to in trips:
        diff[start] += people     # they get in at `start`
        diff[to] -= people        # and get out at `to`, before anyone gets in there
    in_car = 0
    for change in diff:
        in_car += change
        if in_car > capacity:
            return False
    return True


class Solution:
    def carPooling(self, trips, capacity):
        return car_pooling(trips=trips, capacity=capacity)
