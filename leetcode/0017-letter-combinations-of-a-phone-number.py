"""LeetCode 17. Letter Combinations of a Phone Number (Medium)
https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Explained in lesson 16.1: https://s-masif.github.io/dsa/recursion/backtracking-subsets/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


KEYS = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}


def combinations(n: int, k: int) -> list[list[int]]:
    """All ways to pick k numbers from 1..n, each list increasing."""
    result, path = [], []

    def choose(start: int) -> None:
        if len(path) == k:
            result.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):  # prune: leave room for the rest
            path.append(x)
            choose(x + 1)
            path.pop()

    choose(1)
    return result


def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []                     # no digits: no combinations (not one empty string)
    out, path = [], []

    def choose(i: int) -> None:
        if i == len(digits):
            out.append("".join(path))
            return
        for letter in KEYS[digits[i]]:   # one level per digit, one branch per letter on that key
            path.append(letter)
            choose(i + 1)
            path.pop()

    choose(0)
    return out


class Solution:
    def letterCombinations(self, digits):
        return letter_combinations(digits=digits)
