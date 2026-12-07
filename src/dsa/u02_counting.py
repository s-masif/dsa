"""Lessons 2.1-2.3: loops whose step counts are stated exactly in the lesson (and checked in tests)."""


# --8<-- [start:single]
def count_single(n: int) -> int:
    steps = 0
    for i in range(n):
        steps += 1
    return steps
# --8<-- [end:single]


# --8<-- [start:nested]
def count_nested(n: int) -> int:
    steps = 0
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps
# --8<-- [end:nested]


# --8<-- [start:triangle]
def count_pairs(n: int) -> int:
    steps = 0
    for i in range(n):
        for j in range(i + 1, n):  # only j after i
            steps += 1
    return steps
# --8<-- [end:triangle]


# --8<-- [start:halving]
def count_halving(n: int) -> int:
    steps = 0
    while n > 0:
        n //= 2
        steps += 1
    return steps
# --8<-- [end:halving]


# --8<-- [start:sequential]
def count_sequential(n: int) -> int:
    steps = 0
    for i in range(n):
        steps += 1
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps
# --8<-- [end:sequential]


# --8<-- [start:doubling-inner]
def count_doubling_inner(n: int) -> int:
    steps = 0
    size = 1
    while size <= n:
        for _ in range(size):
            steps += 1
        size *= 2
    return steps
# --8<-- [end:doubling-inner]


# --8<-- [start:dynarray]
class DynamicArray:
    """A list-like array that doubles its capacity when full.

    `copies` counts how many items were moved during all regrowths.
    """

    def __init__(self) -> None:
        self.capacity = 1
        self.size = 0
        self.slots = [None]
        self.copies = 0

    def append(self, x) -> None:
        if self.size == self.capacity:
            self.capacity *= 2
            new_slots = [None] * self.capacity
            for i in range(self.size):  # move every item
                new_slots[i] = self.slots[i]
                self.copies += 1
            self.slots = new_slots
        self.slots[self.size] = x
        self.size += 1
# --8<-- [end:dynarray]


# --8<-- [start:linear-search]
def linear_search(items: list, target) -> tuple[int, int]:
    """Return (index or -1, number of comparisons made)."""
    comparisons = 0
    for i, x in enumerate(items):
        comparisons += 1
        if x == target:
            return i, comparisons
    return -1, comparisons
# --8<-- [end:linear-search]
