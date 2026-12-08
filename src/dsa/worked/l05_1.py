"""Lesson 5.1 worked problems: hash maps and sets."""
from dsa.worked import lc


def _isomorphic_brute(s, t):
    # same "shape": the first-occurrence index pattern of both strings matches
    return [s.index(c) for c in s] == [t.index(c) for c in t]


# --8<-- [start:lc205]
def is_isomorphic(s: str, t: str) -> bool:
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
            return False          # a is already mapped elsewhere, or b is already taken by another letter
        s_to_t[a] = b
        t_to_s[b] = a
    return True
# --8<-- [end:lc205]


def _gen_iso(rng):
    n = rng.randint(1, 8)
    return {"s": "".join(rng.choice("abc") for _ in range(n)), "t": "".join(rng.choice("xyz") for _ in range(n))}


lc(205, brute=_isomorphic_brute, gen=_gen_iso)(is_isomorphic)


def _consecutive_brute(nums):
    values = sorted(set(nums))
    best = run = 0
    for i, v in enumerate(values):
        run = run + 1 if i and v == values[i - 1] + 1 else 1
        best = max(best, run)
    return best


# --8<-- [start:lc128]
def longest_consecutive(nums: list[int]) -> int:
    present = set(nums)
    best = 0
    for x in present:
        if x - 1 in present:
            continue              # x is not the start of a run; the run's start will count it
        length = 1
        while x + length in present:
            length += 1
        best = max(best, length)
    return best
# --8<-- [end:lc128]


lc(128, brute=_consecutive_brute,
   gen=lambda rng: {"nums": [rng.randint(-8, 8) for _ in range(rng.randint(0, 14))]})(longest_consecutive)


def _sudoku_brute(board):
    def ok(cells):
        digits = [c for c in cells if c != "."]
        return len(digits) == len(set(digits))
    rows = all(ok(board[r]) for r in range(9))
    cols = all(ok([board[r][c] for r in range(9)]) for c in range(9))
    boxes = all(ok([board[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)])
                for br in (0, 3, 6) for bc in (0, 3, 6))
    return rows and cols and boxes


def _gen_board(rng):
    board = [["."] * 9 for _ in range(9)]
    for _ in range(rng.randint(0, 25)):
        board[rng.randrange(9)][rng.randrange(9)] = str(rng.randint(1, 9))
    return {"board": board}


# --8<-- [start:lc36]
def is_valid_sudoku(board: list[list[str]]) -> bool:
    seen = set()
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == ".":
                continue
            keys = (("row", r, d), ("col", c, d), ("box", r // 3, c // 3, d))
            if any(k in seen for k in keys):
                return False      # this digit already appeared in the same row, column or box
            seen.update(keys)
    return True
# --8<-- [end:lc36]


lc(36, brute=_sudoku_brute, gen=_gen_board)(is_valid_sudoku)
