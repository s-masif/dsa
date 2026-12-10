"""LeetCode 278. First Bad Version (Easy)
https://leetcode.com/problems/first-bad-version/

Explained in lesson 12.2: https://s-masif.github.io/dsa/core/bounds/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode provides isBadVersion() as a global function.
"""


def first_bad_version(n: int, is_bad) -> int:
    """is_bad(v) is LeetCode's isBadVersion API: False for every version before the first bad one, True after."""
    lo, hi = 1, n                 # the answer is in [lo, hi]; version n is known to be bad
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid              # mid is bad: the first bad one is mid or earlier
        else:
            lo = mid + 1          # mid is good: the first bad one is later
    return lo


class Solution:
    def firstBadVersion(self, n):
        return first_bad_version(n, isBadVersion)
