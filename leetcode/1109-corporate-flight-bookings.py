"""LeetCode 1109. Corporate Flight Bookings (Medium)
https://leetcode.com/problems/corporate-flight-bookings/

Explained in lesson 8.3: https://s-masif.github.io/dsa/core/difference-arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def corp_flight_bookings(bookings: list[list[int]], n: int) -> list[int]:
    diff = [0] * (n + 1)
    for first, last, seats in bookings:     # flights are numbered from 1
        diff[first - 1] += seats            # the extra seats start at flight `first`
        diff[last] -= seats                 # and stop after flight `last` (index last - 1)
    answer, running = [], 0
    for i in range(n):
        running += diff[i]
        answer.append(running)
    return answer


class Solution:
    def corpFlightBookings(self, bookings, n):
        return corp_flight_bookings(bookings=bookings, n=n)
