"""Lessons 16.1 and 16.2: backtracking."""


# --8<-- [start:subsets]
def subsets(nums: list[int]) -> list[list[int]]:
    result, path = [], []

    def choose(i: int) -> None:
        if i == len(nums):  # a decision has been made for every item
            result.append(path[:])  # save a copy (lesson 1.1)
            return
        choose(i + 1)  # choice 1: leave nums[i] out
        path.append(nums[i])  # choice 2: take nums[i] ...
        choose(i + 1)
        path.pop()  # ... and undo it before returning

    choose(0)
    return result
# --8<-- [end:subsets]


def trace_subsets(nums: list) -> dict:
    steps, path = [], []

    def choose(i):
        if i == len(nums):
            steps.append({"arrays": {"path": path[:] or [None]}, "note": f"All decided: record {path}."})
            return
        steps.append({"arrays": {"path": path[:] or [None]}, "highlight": {"nums": [i]},
                      "note": f"Decide nums[{i}] = {nums[i]}: first leave it out."})
        choose(i + 1)
        path.append(nums[i])
        steps.append({"arrays": {"path": path[:]}, "highlight": {"nums": [i]},
                      "note": f"Now take {nums[i]}."})
        choose(i + 1)
        path.pop()
        steps.append({"arrays": {"path": path[:] or [None]},
                      "note": f"Undo: remove {nums[i]} and go back up."})

    choose(0)
    return {"caption": "Each item is a yes/no decision; path holds the current choices.",
            "arrays": [{"name": "nums", "values": nums}, {"name": "path", "values": [None], "showIndex": False}],
            "steps": steps}


# --8<-- [start:combinations]
def combinations(n: int, k: int) -> list[list[int]]:
    """All ways to pick k numbers from 1..n, each list increasing."""
    result, path = [], []

    def choose(start: int) -> None:
        if len(path) == k:
            result.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):  # prune: leave room for the rest
            path.append(x)
            choose(x + 1)
            path.pop()

    choose(1)
    return result
# --8<-- [end:combinations]


# --8<-- [start:combination-sum]
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Lists of candidates (each reusable) summing to target; candidates are distinct positives."""
    candidates = sorted(candidates)
    result, path = [], []

    def choose(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # sorted: every later candidate is too big as well
            path.append(candidates[i])
            choose(i, remaining - candidates[i])  # i, not i + 1: may reuse it
            path.pop()

    choose(0, target)
    return result
# --8<-- [end:combination-sum]


# --8<-- [start:permutations]
def permutations(nums: list[int]) -> list[list[int]]:
    result, path = [], []
    used = [False] * len(nums)

    def choose() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(x)
            choose()
            path.pop()
            used[i] = False

    choose()
    return result
# --8<-- [end:permutations]


# --8<-- [start:subsets-dup]
def subsets_with_duplicates(nums: list[int]) -> list[list[int]]:
    """All distinct subsets when nums may contain repeated values."""
    nums = sorted(nums)  # equal values become neighbours
    result, path = [], []

    def choose(start: int) -> None:
        result.append(path[:])  # every node of the tree is a subset
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue  # same value as the previous option at this level: same subtree
            path.append(nums[i])
            choose(i + 1)
            path.pop()

    choose(0)
    return result
# --8<-- [end:subsets-dup]


# --8<-- [start:n-queens]
def count_n_queens(n: int) -> int:
    """Ways to place n queens on an n x n board with no two attacking each other."""
    cols, diag, anti = set(), set(), set()

    def place(row: int) -> int:
        if row == n:
            return 1
        ways = 0
        for c in range(n):
            if c in cols or row - c in diag or row + c in anti:
                continue  # prune: this square is attacked
            cols.add(c)
            diag.add(row - c)  # same value along a \ diagonal
            anti.add(row + c)  # same value along a / diagonal
            ways += place(row + 1)
            cols.remove(c)  # undo all three marks
            diag.remove(row - c)
            anti.remove(row + c)
        return ways

    return place(0)
# --8<-- [end:n-queens]


# --8<-- [start:word-search]
def word_exists(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def match(r: int, c: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        saved, board[r][c] = board[r][c], "#"  # mark as used on this path
        found = any(match(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        board[r][c] = saved  # undo the mark
        return found

    return any(match(r, c, 0) for r in range(rows) for c in range(cols))
# --8<-- [end:word-search]


TRACES = {"subsets": lambda: trace_subsets([1, 2, 3])}


def permutations_unique(nums: list[int]) -> list[list[int]]:
    """Distinct permutations; the duplicate rule stated in lesson 16.2."""
    nums = sorted(nums)
    result, path, used = [], [], [False] * len(nums)

    def choose() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i] or (i > 0 and nums[i] == nums[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            path.append(nums[i])
            choose()
            path.pop()
            used[i] = False

    choose()
    return result
