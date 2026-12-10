"""LeetCode 43. Multiply Strings (Medium)
https://leetcode.com/problems/multiply-strings/

Explained in lesson 4.2: https://s-masif.github.io/dsa/core/strings/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def multiply(num1: str, num2: str) -> str:
    m, n = len(num1), len(num2)
    digits = [0] * (m + n)                # the product has at most m + n digits
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            # digit i of num1 times digit j of num2 lands in position i + j + 1, carry goes to i + j
            total = digits[i + j + 1] + int(num1[i]) * int(num2[j])
            digits[i + j + 1] = total % 10
            digits[i + j] += total // 10
    out = "".join(map(str, digits)).lstrip("0")
    return out or "0"


class Solution:
    def multiply(self, num1, num2):
        return multiply(num1=num1, num2=num2)
