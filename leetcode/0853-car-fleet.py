"""LeetCode 853. Car Fleet (Medium)
https://leetcode.com/problems/car-fleet/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from fractions import Fraction


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    cars = sorted(zip(position, speed), reverse=True)    # closest to the target first
    fleets, slowest_ahead = 0, Fraction(0)
    for p, s in cars:
        arrival = Fraction(target - p, s)               # exact: no rounding when two times are equal
        if arrival > slowest_ahead:                     # can't catch the fleet ahead: a new fleet
            fleets += 1
            slowest_ahead = arrival
        # otherwise it catches up by the target and joins that fleet, arriving at its time
    return fleets


class Solution:
    def carFleet(self, target, position, speed):
        return car_fleet(target=target, position=position, speed=speed)
