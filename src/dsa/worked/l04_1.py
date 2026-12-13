"""Lesson 4.1 worked problems: arrays and index arithmetic."""
from dsa.worked import lc


def _rotate_brute(nums, k):
    for _ in range(k):
        nums.insert(0, nums.pop())


# --8<-- [start:lc189]
def rotate(nums: list[int], k: int) -> None:
    def reverse(i: int, j: int) -> None:
        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i, j = i + 1, j - 1

    n = len(nums)
    k %= n                 # rotating by n changes nothing, so only k mod n matters
    reverse(0, n - 1)      # [1,2,3,4,5,6,7] -> [7,6,5,4,3,2,1]
    reverse(0, k - 1)      # first k back in order:  [5,6,7,4,3,2,1]
    reverse(k, n - 1)      # the rest back in order: [5,6,7,1,2,3,4]
# --8<-- [end:lc189]


lc(189, result="arg:nums", brute=_rotate_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 9))],
                    "k": rng.randint(0, 20)})(rotate)


def _spiral_brute(matrix):
    rows, cols = len(matrix), len(matrix[0])
    seen, out = set(), []
    r = c = d = 0
    steps = ((0, 1), (1, 0), (0, -1), (-1, 0))
    for _ in range(rows * cols):
        out.append(matrix[r][c])
        seen.add((r, c))
        nr, nc = r + steps[d][0], c + steps[d][1]
        if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in seen:
            d = (d + 1) % 4
            nr, nc = r + steps[d][0], c + steps[d][1]
        r, c = nr, nc
    return out


# --8<-- [start:lc54]
def spiral_order(matrix: list[list[int]]) -> list[int]:
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    out = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):          # along the top row, left to right
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):          # down the right column
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:                         # a bottom row is left only if rows remain
            for c in range(right, left - 1, -1):  # along the bottom row, right to left
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:                         # a left column is left only if columns remain
            for r in range(bottom, top - 1, -1):  # up the left column
                out.append(matrix[r][left])
            left += 1
    return out
# --8<-- [end:lc54]


def _gen_grid(rng):
    rows, cols = rng.randint(1, 6), rng.randint(1, 6)
    return {"matrix": [[rng.randint(-9, 9) for _ in range(cols)] for _ in range(rows)]}


lc(54, brute=_spiral_brute, gen=_gen_grid)(spiral_order)


def _rotate_image_brute(matrix):
    n = len(matrix)
    turned = [[matrix[n - 1 - c][r] for c in range(n)] for r in range(n)]
    matrix[:] = turned


# --8<-- [start:lc48]
def rotate_image(matrix: list[list[int]]) -> None:
    n = len(matrix)
    for r in range(n):                 # 1. transpose: swap across the main diagonal
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:                 # 2. reverse each row
        row.reverse()
# --8<-- [end:lc48]


def _gen_square(rng):
    n = rng.randint(1, 6)
    return {"matrix": [[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)]}


lc(48, result="arg:matrix", brute=_rotate_image_brute, gen=_gen_square)(rotate_image)


# --8<-- [start:lc73]
def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    zero_rows = {r for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    zero_cols = {c for r in range(rows) for c in range(cols) if matrix[r][c] == 0}
    for r in range(rows):                 # only now change anything, so new zeros can't spread
        for c in range(cols):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0
# --8<-- [end:lc73]


def _zeroes_brute(matrix):
    original = [row[:] for row in matrix]
    for r, row in enumerate(original):
        for c, v in enumerate(row):
            if v == 0:
                for k in range(len(row)):
                    matrix[r][k] = 0
                for k in range(len(original)):
                    matrix[k][c] = 0


lc(73, result="arg:matrix", brute=_zeroes_brute,
   gen=lambda rng: (lambda r, c: {"matrix": [[rng.choice([0, 1, 2, 3]) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(set_zeroes)
