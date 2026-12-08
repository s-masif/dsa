"""Lesson 15.4 worked problems: counting sort."""
from dsa.worked import lc


# --8<-- [start:lc1122]
def relative_sort_array(arr1: list[int], arr2: list[int]) -> list[int]:
    counts = [0] * 1001                  # the problem promises values from 0 to 1000
    for x in arr1:
        counts[x] += 1
    out = []
    for x in arr2:                       # first the values of arr2, in arr2's order
        out.extend([x] * counts[x])
        counts[x] = 0
    for x in range(1001):                # then everything else, in increasing order
        out.extend([x] * counts[x])
    return out
# --8<-- [end:lc1122]


def _relative_brute(arr1, arr2):
    order = {v: i for i, v in enumerate(arr2)}
    return sorted(arr1, key=lambda v: (order.get(v, len(arr2)), v))


def _gen_relative(rng):
    arr2 = rng.sample(range(0, 12), rng.randint(1, 5))
    arr1 = [rng.choice(arr2) for _ in range(rng.randint(1, 8))] + [rng.randint(0, 15) for _ in range(rng.randint(0, 4))]
    rng.shuffle(arr1)
    return {"arr1": arr1, "arr2": arr2}


lc(1122, brute=_relative_brute, gen=_gen_relative)(relative_sort_array)


# --8<-- [start:lc274]
def h_index(citations: list[int]) -> int:
    n = len(citations)
    counts = [0] * (n + 1)               # counts[c] = papers with exactly c citations; counts[n] = n or more
    for c in citations:
        counts[min(c, n)] += 1           # an h-index can't exceed n, so bigger counts all go in the last slot
    at_least = 0                         # papers with at least h citations, as h goes down
    for h in range(n, -1, -1):
        at_least += counts[h]
        if at_least >= h:
            return h                     # the first h (from the top) that has enough papers
    return 0
# --8<-- [end:lc274]


def _h_brute(citations):
    return max(h for h in range(len(citations) + 1) if sum(c >= h for c in citations) >= h)


lc(274, brute=_h_brute,
   gen=lambda rng: {"citations": [rng.randint(0, 10) for _ in range(rng.randint(1, 10))]})(h_index)
