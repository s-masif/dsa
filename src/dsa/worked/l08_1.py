"""Lesson 8.1 worked problems: prefix sums."""
from math import prod

from dsa.u08_prefix import build_grid_prefix, grid_sum, product_except_self
from dsa.worked import lc


def _pivot_brute(nums):
    for i in range(len(nums)):
        if sum(nums[:i]) == sum(nums[i + 1:]):
            return i
    return -1


# --8<-- [start:lc724]
def pivot_index(nums: list[int]) -> int:
    total = sum(nums)
    left = 0                      # sum of everything before i
    for i, x in enumerate(nums):
        right = total - left - x  # sum of everything after i
        if left == right:
            return i              # the leftmost pivot, because we go left to right
        left += x
    return -1
# --8<-- [end:lc724]


lc(724, brute=_pivot_brute,
   gen=lambda rng: {"nums": [rng.randint(-3, 3) for _ in range(rng.randint(1, 10))]})(pivot_index)


def _except_self_brute(nums):
    return [prod(nums[:i] + nums[i + 1:]) for i in range(len(nums))]


lc(238, brute=_except_self_brute,
   gen=lambda rng: {"nums": [rng.randint(-3, 3) for _ in range(rng.randint(2, 8))]})(product_except_self)


# --8<-- [start:lc304]
class NumMatrix:
    def __init__(self, matrix: list[list[int]]) -> None:
        self.P = build_grid_prefix(matrix)   # P[r][c] = sum of the rectangle above and left of (r, c)

    def sum_region(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return grid_sum(self.P, row1, col1, row2, col2)
# --8<-- [end:lc304]


class _NumMatrixBrute:
    def __init__(self, matrix):
        self.m = matrix

    def sum_region(self, row1, col1, row2, col2):
        return sum(self.m[r][c] for r in range(row1, row2 + 1) for c in range(col1, col2 + 1))


def _gen_matrix_ops(rng):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    matrix = [[rng.randint(-5, 5) for _ in range(cols)] for _ in range(rows)]
    ops, args = ["NumMatrix"], [[matrix]]
    for _ in range(rng.randint(1, 6)):
        r1, r2 = sorted(rng.randrange(rows) for _ in range(2))
        c1, c2 = sorted(rng.randrange(cols) for _ in range(2))
        ops.append("sumRegion")
        args.append([r1, c1, r2, c2])
    return ops, args


lc(304, compare="design", brute=_NumMatrixBrute, gen=_gen_matrix_ops)(NumMatrix)
