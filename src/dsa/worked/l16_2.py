"""Lesson 16.2 worked problems: permutations, duplicates and constraints."""
import itertools

from dsa.u16_backtracking import permutations, permutations_unique, subsets_with_duplicates, word_exists
from dsa.worked import lc

lc(46, compare="sets", brute=lambda nums: [list(p) for p in itertools.permutations(nums)],
   gen=lambda rng: {"nums": rng.sample(range(-5, 6), rng.randint(1, 5))})(permutations)

lc(47, compare="sets", brute=lambda nums: [list(p) for p in set(itertools.permutations(nums))],
   gen=lambda rng: {"nums": [rng.randint(0, 2) for _ in range(rng.randint(1, 6))]})(permutations_unique)

lc(90, compare="sets",
   brute=lambda nums: [list(c) for c in {tuple(sorted(c)) for r in range(len(nums) + 1)
                                         for c in itertools.combinations(nums, r)}],
   gen=lambda rng: {"nums": [rng.randint(0, 3) for _ in range(rng.randint(1, 7))]})(subsets_with_duplicates)


def _word_brute(board, word):
    rows, cols = len(board), len(board[0])
    cells = [(r, c) for r in range(rows) for c in range(cols)]
    for path in itertools.permutations(cells, len(word)):
        if all(board[r][c] == ch for (r, c), ch in zip(path, word)) and \
                all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])):
            return True
    return False


def _gen_board(rng):
    rows, cols = rng.randint(1, 3), rng.randint(1, 3)
    return {"board": [[rng.choice("ab") for _ in range(cols)] for _ in range(rows)],
            "word": "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))}


lc(79, brute=_word_brute, gen=_gen_board, trials=150)(word_exists)


# --8<-- [start:lc40]
def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    nums = sorted(candidates)
    out, path = [], []

    def choose(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue              # same value as the previous option at this level: same answers again
            if nums[i] > remaining:
                break                 # sorted, so every later number is too big as well
            path.append(nums[i])
            choose(i + 1, remaining - nums[i])   # i + 1: each number is used at most once
            path.pop()

    choose(0, target)
    return out
# --8<-- [end:lc40]


def _comb2_brute(candidates, target):
    return [list(c) for c in {tuple(sorted(c)) for r in range(1, len(candidates) + 1)
                              for c in itertools.combinations(candidates, r) if sum(c) == target}]


lc(40, compare="sets", brute=_comb2_brute,
   gen=lambda rng: {"candidates": [rng.randint(1, 5) for _ in range(rng.randint(1, 8))],
                    "target": rng.randint(1, 10)})(combination_sum2)


# --8<-- [start:lc131]
def partition(s: str) -> list[list[str]]:
    out, path = [], []

    def choose(start: int) -> None:
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):    # the next piece is s[start:end]
            piece = s[start:end]
            if piece == piece[::-1]:                 # only palindromic pieces may be chosen
                path.append(piece)
                choose(end)
                path.pop()

    choose(0)
    return out
# --8<-- [end:lc131]


def _partition_brute(s):
    out = []
    for cuts in itertools.product((0, 1), repeat=max(len(s) - 1, 0)):
        pieces, start = [], 0
        for i, cut in enumerate(cuts, 1):
            if cut:
                pieces.append(s[start:i])
                start = i
        pieces.append(s[start:])
        if all(p == p[::-1] for p in pieces):
            out.append(pieces)
    return out


lc(131, compare="sorted", brute=_partition_brute,
   gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(1, 8)))})(partition)


# --8<-- [start:lc51]
def solve_n_queens(n: int) -> list[list[str]]:
    boards, queen_col = [], []                  # queen_col[r] = column of the queen in row r
    cols, diag, anti = set(), set(), set()

    def place(row: int) -> None:
        if row == n:
            boards.append(["." * c + "Q" + "." * (n - c - 1) for c in queen_col])
            return
        for c in range(n):
            if c in cols or row - c in diag or row + c in anti:
                continue                        # attacked: prune
            cols.add(c)
            diag.add(row - c)
            anti.add(row + c)
            queen_col.append(c)
            place(row + 1)
            queen_col.pop()                     # undo everything we marked
            cols.remove(c)
            diag.remove(row - c)
            anti.remove(row + c)

    place(0)
    return boards
# --8<-- [end:lc51]


def _queens_brute(n):
    out = []
    for perm in itertools.permutations(range(n)):   # one queen per row and per column
        if len({r - c for r, c in enumerate(perm)}) == n and len({r + c for r, c in enumerate(perm)}) == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in perm])
    return out


lc(51, compare="sorted", brute=_queens_brute, gen=lambda rng: {"n": rng.randint(1, 7)}, trials=20)(solve_n_queens)
