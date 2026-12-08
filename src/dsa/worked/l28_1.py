"""Lesson 28.1 worked problems: two-dimensional DP."""
import itertools
from functools import lru_cache
from math import comb

from dsa.u26_greedy_dp import edit_distance, grid_paths, lcs_length
from dsa.worked import lc


def unique_paths_with_obstacles(obstacleGrid: list[list[int]]) -> int:  # noqa: N803
    return grid_paths(obstacleGrid)


def _paths_brute(obstacleGrid):  # noqa: N803
    rows, cols = len(obstacleGrid), len(obstacleGrid[0])
    count = 0
    for downs in itertools.combinations(range(rows + cols - 2), rows - 1):   # which moves go down
        r = c = 0
        ok = obstacleGrid[0][0] == 0
        for step in range(rows + cols - 2):
            r, c = (r + 1, c) if step in downs else (r, c + 1)
            ok = ok and obstacleGrid[r][c] == 0
        count += ok
    return count


lc(63, brute=_paths_brute,
   gen=lambda rng: (lambda r, c: {"obstacleGrid": [[int(rng.random() < 0.2) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(unique_paths_with_obstacles)


def lcs_lc(text1: str, text2: str) -> int:
    return lcs_length(text1, text2)


def _lcs_brute(text1, text2):
    for k in range(min(len(text1), len(text2)), 0, -1):
        subs = {"".join(c) for c in itertools.combinations(text1, k)}
        if any("".join(c) in subs for c in itertools.combinations(text2, k)):
            return k
    return 0


lc(1143, brute=_lcs_brute,
   gen=lambda rng: {"text1": "".join(rng.choice("abc") for _ in range(rng.randint(1, 7))),
                    "text2": "".join(rng.choice("abc") for _ in range(rng.randint(1, 7)))})(lcs_lc)


def edit_distance_lc(word1: str, word2: str) -> int:
    return edit_distance(word1, word2)


def _edit_brute(word1, word2):
    @lru_cache(maxsize=None)
    def d(i, j):
        if i == 0 or j == 0:
            return i + j
        return min(d(i - 1, j) + 1, d(i, j - 1) + 1, d(i - 1, j - 1) + (word1[i - 1] != word2[j - 1]))
    return d(len(word1), len(word2))


lc(72, brute=_edit_brute,
   gen=lambda rng: {"word1": "".join(rng.choice("abc") for _ in range(rng.randint(0, 7))),
                    "word2": "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))})(edit_distance_lc)


# --8<-- [start:lc62]
def unique_paths(m: int, n: int) -> int:
    row = [1] * n                      # the top row: one way to reach each cell, moving right only
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]       # from above (old row[c]) plus from the left (new row[c - 1])
    return row[n - 1]
# --8<-- [end:lc62]


lc(62, brute=lambda m, n: comb(m + n - 2, m - 1),
   gen=lambda rng: {"m": rng.randint(1, 12), "n": rng.randint(1, 12)})(unique_paths)


# --8<-- [start:lc64]
def min_path_sum(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    best = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0:
                best[r][c] = grid[0][0]
            else:
                above = best[r - 1][c] if r > 0 else float("inf")
                left = best[r][c - 1] if c > 0 else float("inf")
                best[r][c] = grid[r][c] + min(above, left)    # arrive from the cheaper side
    return best[rows - 1][cols - 1]
# --8<-- [end:lc64]


def _min_sum_brute(grid):
    rows, cols = len(grid), len(grid[0])
    best = float("inf")
    for downs in itertools.combinations(range(rows + cols - 2), rows - 1):
        r = c = 0
        total = grid[0][0]
        for step in range(rows + cols - 2):
            r, c = (r + 1, c) if step in downs else (r, c + 1)
            total += grid[r][c]
        best = min(best, total)
    return best


lc(64, brute=_min_sum_brute,
   gen=lambda rng: (lambda r, c: {"grid": [[rng.randint(0, 9) for _ in range(c)] for _ in range(r)]})(
       rng.randint(1, 5), rng.randint(1, 5)))(min_path_sum)


# --8<-- [start:lc647]
def count_substrings(s: str) -> int:
    n = len(s)
    pal = [[False] * n for _ in range(n)]          # pal[i][j]: is s[i..j] a palindrome?
    count = 0
    for i in range(n - 1, -1, -1):                  # i from the right, so pal[i + 1][...] is ready
        for j in range(i, n):
            # ends match, and the inside (if there is one) is a palindrome
            if s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
                count += 1
    return count
# --8<-- [end:lc647]


def _pal_count_brute(s):
    return sum(s[i:j] == s[i:j][::-1] for i in range(len(s)) for j in range(i + 1, len(s) + 1))


lc(647, brute=_pal_count_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(1, 10)))})(count_substrings)


# --8<-- [start:lc5]
def longest_palindrome(s: str) -> str:
    best_start, best_len = 0, 1
    for centre in range(2 * len(s) - 1):           # 2n - 1 centres: on each letter and between each pair
        lo, hi = centre // 2, (centre + 1) // 2
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            lo, hi = lo - 1, hi + 1                # grow outwards while the ends match
        length = hi - lo - 1
        if length > best_len:
            best_start, best_len = lo + 1, length
    return s[best_start:best_start + best_len]
# --8<-- [end:lc5]


def _longest_pal_ok(answer, s):
    longest = max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1])
    return answer in s and answer == answer[::-1] and len(answer) == longest


lc(5, compare="valid", brute=_longest_pal_ok,
   gen=lambda rng: {"s": "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))})(longest_palindrome)


# --8<-- [start:lc97]
def is_interleave(s1: str, s2: str, s3: str) -> bool:
    if len(s1) + len(s2) != len(s3):
        return False
    # ok[j] (for the current i): can s1[:i] and s2[:j] interleave into s3[:i + j]?
    ok = [False] * (len(s2) + 1)
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i == 0 and j == 0:
                ok[j] = True
            else:
                from_s1 = i > 0 and ok[j] and s1[i - 1] == s3[i + j - 1]       # last letter came from s1
                from_s2 = j > 0 and ok[j - 1] and s2[j - 1] == s3[i + j - 1]   # last letter came from s2
                ok[j] = from_s1 or from_s2
    return ok[len(s2)]
# --8<-- [end:lc97]


def _interleave_brute(s1, s2, s3):
    if len(s1) + len(s2) != len(s3):
        return False
    for picks in itertools.combinations(range(len(s3)), len(s1)):
        a = "".join(s3[i] for i in picks)
        b = "".join(s3[i] for i in range(len(s3)) if i not in picks)
        if a == s1 and b == s2:
            return True
    return False


def _gen_interleave(rng):
    s1 = "".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
    s2 = "".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
    letters = list(s1 + s2)
    rng.shuffle(letters)
    return {"s1": s1, "s2": s2, "s3": "".join(letters) if rng.random() < 0.8 else "".join(letters) + "a"}


lc(97, brute=_interleave_brute, gen=_gen_interleave)(is_interleave)


# --8<-- [start:lc115]
def num_distinct(s: str, t: str) -> int:
    # ways[j] (after reading part of s): number of ways the letters read so far can form t[:j]
    ways = [1] + [0] * len(t)                      # the empty t can be formed exactly one way
    for ch in s:
        for j in range(len(t), 0, -1):             # right to left, so each letter of s is used once per t-position
            if t[j - 1] == ch:
                ways[j] += ways[j - 1]             # use ch as the j-th letter of t
    return ways[len(t)]
# --8<-- [end:lc115]


def _distinct_brute(s, t):
    return sum("".join(c) == t for c in itertools.combinations(s, len(t)))


lc(115, brute=_distinct_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(1, 9))),
                    "t": "".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))})(num_distinct)
