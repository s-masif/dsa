"""LeetCode 134. Gas Station (Medium)
https://leetcode.com/problems/gas-station/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def gas_station_start(gas: list[int], cost: list[int]) -> int:
    """Index from which a full loop is possible, or -1."""
    if sum(gas) < sum(cost):
        return -1
    start, tank = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:  # cannot get from start to i + 1: no station in start..i works either
            start, tank = i + 1, 0
    return start


class Solution:
    def canCompleteCircuit(self, gas, cost):
        return gas_station_start(gas=gas, cost=cost)
