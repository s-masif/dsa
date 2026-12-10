"""LeetCode 1979. Find Greatest Common Divisor of Array (Easy)
https://leetcode.com/problems/find-greatest-common-divisor-of-array/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b  # gcd(a, b) = gcd(b, a mod b)
    return abs(a)


def find_gcd(nums: list[int]) -> int:
    return gcd(min(nums), max(nums))      # Euclid on the smallest and largest values


class Solution:
    def findGCD(self, nums):
        return find_gcd(nums=nums)
