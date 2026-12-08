"""Lesson 0.2 worked problem: Best Time to Buy and Sell Stock."""
from dsa.u00_routine import max_profit, max_profit_brute
from dsa.worked import lc

lc(121, brute=lambda prices: max_profit_brute(prices),
   gen=lambda rng: {"prices": [rng.randint(0, 9) for _ in range(rng.randint(1, 10))]})(max_profit)
