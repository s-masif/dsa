"""LeetCode 739. Daily Temperatures (Medium)
https://leetcode.com/problems/daily-temperatures/

Explained in lesson 10.3: https://s-masif.github.io/dsa/core/monotonic-stack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    wait = [0] * len(temperatures)
    stack = []                        # days still waiting for a warmer day; their temperatures decrease
    for today, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            day = stack.pop()
            wait[day] = today - day   # today is the first warmer day after `day`
        stack.append(today)
    return wait                       # days left on the stack keep their 0: no warmer day came


class Solution:
    def dailyTemperatures(self, temperatures):
        return daily_temperatures(temperatures=temperatures)
