"""Lessons 4.1 and 4.2: arrays and strings."""


# --8<-- [start:insert]
def insert_at(slots: list, size: int, index: int, value) -> int:
    """Insert value at index into slots[0:size]; slots has spare room.

    Returns the new size. Every item from index onwards moves one place right,
    starting from the end so nothing is overwritten.
    """
    if size == len(slots):
        raise ValueError("no spare room")
    if not 0 <= index <= size:
        raise IndexError(index)
    for i in range(size, index, -1):  # from the end down to index + 1
        slots[i] = slots[i - 1]
    slots[index] = value
    return size + 1
# --8<-- [end:insert]


# --8<-- [start:delete]
def delete_at(slots: list, size: int, index: int) -> int:
    """Remove the item at index from slots[0:size]. Returns the new size."""
    if not 0 <= index < size:
        raise IndexError(index)
    for i in range(index, size - 1):  # shift later items left
        slots[i] = slots[i + 1]
    slots[size - 1] = None
    return size - 1
# --8<-- [end:delete]


def trace_insert(values: list, index: int, value) -> dict:
    slots = values + [None]
    size = len(values)
    steps = [{"arrays": {"slots": slots[:]}, "note": f"Insert {value} at index {index}. One spare slot at the end."}]
    for i in range(size, index, -1):
        slots[i] = slots[i - 1]
        steps.append({"arrays": {"slots": slots[:]}, "highlight": {"slots": [i]}, "pointers": {"i": ["slots", i]},
                      "note": f"Copy slots[{i - 1}] into slots[{i}]."})
    slots[index] = value
    steps.append({"arrays": {"slots": slots[:]}, "highlight": {"slots": [index]},
                  "note": f"Write {value} into slots[{index}]. {size - index} items had to move."})
    return {"caption": "Inserting into the middle shifts every later item.",
            "arrays": [{"name": "slots", "values": values + [None]}], "steps": steps}


# --8<-- [start:rotate]
def rotate_right(nums: list[int], k: int) -> list[int]:
    """Return a new list: nums rotated right by k places."""
    n = len(nums)
    if n == 0:
        return []
    result = [0] * n
    for i, x in enumerate(nums):
        result[(i + k) % n] = x  # wrap-around index (lesson 3.5)
    return result
# --8<-- [end:rotate]


# --8<-- [start:matrix]
def transpose(grid: list[list[int]]) -> list[list[int]]:
    rows, cols = len(grid), len(grid[0]) if grid else 0
    return [[grid[r][c] for r in range(rows)] for c in range(cols)]
# --8<-- [end:matrix]


# --8<-- [start:join]
def build_with_join(words: list[str]) -> str:
    pieces = []
    for w in words:
        pieces.append(w.upper())
    return " ".join(pieces)
# --8<-- [end:join]


# --8<-- [start:letter-counts]
def letter_counts(s: str) -> list[int]:
    """Counts of 'a'..'z' in a lowercase string, as a list of 26."""
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - ord("a")] += 1
    return counts
# --8<-- [end:letter-counts]


TRACES = {"array-insert": lambda: trace_insert([3, 8, 1, 9, 4], 1, 7)}
