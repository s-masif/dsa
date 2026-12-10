"""LeetCode 204. Count Primes (Medium)
https://leetcode.com/problems/count-primes/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def primes_up_to(n: int) -> list[int]:
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False][: n + 1]
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):  # smaller multiples were crossed out already
                is_prime[multiple] = False
        p += 1
    return [i for i in range(n + 1) if is_prime[i]]


def count_primes(n: int) -> int:
    return len(primes_up_to(n - 1)) if n > 2 else 0    # primes strictly less than n


class Solution:
    def countPrimes(self, n):
        return count_primes(n=n)
