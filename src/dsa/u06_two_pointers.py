"""Lessons 6.1 and 6.2: two pointers."""


# --8<-- [start:pair-sum]
def pair_with_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """nums is sorted ascending. Return indices (i, j), i < j, with nums[i] + nums[j] == target."""
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1  # nums[left] is too small even with the largest partner
        else:
            right -= 1  # nums[right] is too large even with the smallest partner
    return None
# --8<-- [end:pair-sum]


def trace_pair_with_sum(nums: list[int], target: int) -> dict:
    steps, left, right = [], 0, len(nums) - 1
    gone: list[int] = []
    while left < right:
        total = nums[left] + nums[right]
        st = {"pointers": {"left": ["nums", left], "right": ["nums", right]}, "highlight": {"nums": [left, right]},
              "dim": {"nums": gone[:]}, "vars": {"target": target, "sum": total}}
        if total == target:
            st["note"] = f"{nums[left]} + {nums[right]} = {target}. Found."
            steps.append(st)
            break
        if total < target:
            st["note"] = (f"{nums[left]} + {nums[right]} = {total} < {target}. Even the largest partner is too small "
                          f"for {nums[left]}, so discard it: left += 1.")
            gone.append(left)
            left += 1
        else:
            st["note"] = (f"{nums[left]} + {nums[right]} = {total} > {target}. Even the smallest partner is too "
                          f"large for {nums[right]}, so discard it: right -= 1.")
            gone.append(right)
            right -= 1
        steps.append(st)
    return {"caption": "Each step rules out one value for good.", "arrays": [{"name": "nums", "values": nums}],
            "steps": steps}


# --8<-- [start:palindrome]
def is_palindrome(s: str) -> bool:
    """True if s reads the same both ways, ignoring case and non-alphanumerics."""
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True
# --8<-- [end:palindrome]


# --8<-- [start:three-sum]
def three_sum(nums: list[int]) -> list[list[int]]:
    """All distinct triples (as sorted lists) that sum to 0."""
    nums = sorted(nums)
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # same first value as before: same triples
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1  # skip repeated second values
                right -= 1
    return result
# --8<-- [end:three-sum]


# --8<-- [start:max-area]
def max_area(heights: list[int]) -> int:
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        width = right - left
        best = max(best, width * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1  # the shorter side cannot do better with any narrower partner
        else:
            right -= 1
    return best
# --8<-- [end:max-area]


# --8<-- [start:dedupe]
def remove_duplicates(nums: list[int]) -> int:
    """nums is sorted. Keep one copy of each value at the front, in place.

    Returns k: nums[:k] holds the distinct values in order.
    """
    write = 0
    for read in range(len(nums)):
        if write == 0 or nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
# --8<-- [end:dedupe]


def trace_remove_duplicates(nums: list[int]) -> dict:
    a, steps, write = nums[:], [], 0
    for read in range(len(a)):
        keep = write == 0 or a[read] != a[write - 1]
        note = (f"a[read] = {a[read]} is new: copy it to a[write], then write += 1." if keep
                else f"a[read] = {a[read]} equals the last kept value {a[write - 1]}: skip it.")
        if keep:
            a[write] = a[read]
        steps.append({"arrays": {"a": a[:]}, "pointers": {"read": ["a", read], "write": ["a", write]},
                      "window": {"a": [0, write if keep else write - 1]}, "highlight": {"a": [read]},
                      "note": note})
        if keep:
            write += 1
    steps.append({"arrays": {"a": a[:]}, "window": {"a": [0, write - 1]},
                  "note": f"Done: the first {write} slots hold the distinct values."})
    return {"caption": "read scans every item; write marks the end of the kept part (shaded).",
            "arrays": [{"name": "a", "values": nums}], "steps": steps}


# --8<-- [start:move-zeroes]
def move_zeroes(nums: list[int]) -> None:
    """Move all zeros to the end, keeping the order of the others. In place."""
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
# --8<-- [end:move-zeroes]


# --8<-- [start:has-cycle-array]
def find_duplicate(nums: list[int]) -> int:
    """nums has n + 1 values in 1..n, exactly one value repeated (possibly many times).

    Treat i -> nums[i] as a path; the repeated value is where the path enters a cycle.
    Fast/slow pointers (Floyd) find it in O(n) time and O(1) space without changing nums.
    """
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
# --8<-- [end:has-cycle-array]


TRACES = {
    "pair-sum": lambda: trace_pair_with_sum([1, 3, 4, 6, 8, 11, 13], 15),
    "dedupe": lambda: trace_remove_duplicates([1, 1, 2, 3, 3, 3, 4]),
}


def keep_at_most_two(nums: list[int]) -> int:
    """Sorted nums: keep each value at most twice, in place. Rule stated in lesson 6.2."""
    write = 0
    for read in range(len(nums)):
        if write < 2 or nums[read] != nums[write - 2]:
            nums[write] = nums[read]
            write += 1
    return write
