"""Lesson 32.2's LazyTree supports set and add together; check mixed sequences against a plain list."""
import random

from dsa.worked.l32_2 import LazyTree


def test_mixed_set_add_queries_against_a_list():
    rng = random.Random(322)
    for _ in range(300):
        lo, hi = rng.randint(-3, 3), rng.randint(4, 20)
        tree, model = LazyTree(lo, hi), {x: 0 for x in range(lo, hi + 1)}
        for _ in range(rng.randint(1, 25)):
            l = rng.randint(lo, hi)
            r = rng.randint(l, hi)
            op = rng.choice(["set", "add", "max", "min"])
            if op == "set":
                v = rng.randint(-5, 5)
                tree.update(l, r, set_to=v)
                for x in range(l, r + 1):
                    model[x] = v
            elif op == "add":
                v = rng.randint(-5, 5)
                tree.update(l, r, add=v)
                for x in range(l, r + 1):
                    model[x] += v
            else:
                want = (max if op == "max" else min)(model[x] for x in range(l, r + 1))
                assert tree.query(l, r, op) == want
