"""Lessons 13.1 and 13.2: sorting as a tool, intervals."""


# --8<-- [start:merge]
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Merge overlapping closed intervals [start, end]. Touching ones ([1,2],[2,3]) merge too."""
    merged = []
    for start, end in sorted(intervals):  # by start
        if merged and start <= merged[-1][1]:  # overlaps the last merged interval
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
# --8<-- [end:merge]


def trace_merge(intervals: list[list[int]]) -> dict:
    srt = sorted(intervals)
    merged, steps = [], []
    for i, (s, e) in enumerate(srt):
        if merged and s <= merged[-1][1]:
            old = merged[-1][:]
            merged[-1][1] = max(merged[-1][1], e)
            note = f"[{s}, {e}] starts before {old} ends: extend it to {merged[-1]}."
        else:
            merged.append([s, e])
            note = f"[{s}, {e}] starts after the last merged interval ends: start a new one."
        steps.append({"arrays": {"merged": [f"[{a},{b}]" for a, b in merged]}, "highlight": {"sorted": [i]},
                      "note": note})
    return {"caption": "After sorting by start, only the last merged interval can overlap the next one.",
            "arrays": [{"name": "sorted", "values": [f"[{a},{b}]" for a, b in srt]},
                       {"name": "merged", "values": [], "showIndex": False}], "steps": steps}


# --8<-- [start:insert]
def insert_interval(intervals: list[list[int]], new: list[int]) -> list[list[int]]:
    """intervals are sorted and non-overlapping; insert new and merge where needed."""
    result = []
    start, end = new
    i = 0
    while i < len(intervals) and intervals[i][1] < start:  # entirely before new
        result.append(intervals[i])
        i += 1
    while i < len(intervals) and intervals[i][0] <= end:  # overlaps new: absorb it
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    result.extend(intervals[i:])  # entirely after new
    return result
# --8<-- [end:insert]


# --8<-- [start:rooms]
def min_rooms(meetings: list[list[int]]) -> int:
    """Fewest rooms for meetings [start, end), where a meeting ending at t frees its room for one starting at t."""
    events = []
    for start, end in meetings:
        events.append((start, 1))  # a meeting starts: one more room in use
        events.append((end, -1))  # a meeting ends: one room freed
    events.sort()  # at equal times, -1 sorts before +1: free rooms first
    in_use = best = 0
    for _, change in events:
        in_use += change
        best = max(best, in_use)
    return best
# --8<-- [end:rooms]


# --8<-- [start:can-attend]
def can_attend_all(meetings: list[list[int]]) -> bool:
    meetings = sorted(meetings)
    return all(meetings[i - 1][1] <= meetings[i][0] for i in range(1, len(meetings)))
# --8<-- [end:can-attend]


TRACES = {"merge-intervals": lambda: trace_merge([[8, 10], [1, 3], [2, 6], [15, 18], [9, 12]])}
