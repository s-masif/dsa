"""Lessons 10.1-10.4: stacks, queues, monotonic stack, monotonic deque."""
from collections import deque


# --8<-- [start:valid-brackets]
def valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)  # remember the opener
        elif not stack or stack.pop() != pairs[ch]:
            return False  # closer with no matching opener
    return not stack  # every opener must be closed
# --8<-- [end:valid-brackets]


def trace_brackets(s: str) -> dict:
    pairs, stack, steps = {")": "(", "]": "[", "}": "{"}, [], []
    for i, ch in enumerate(s):
        if ch in "([{":
            stack.append(ch)
            note = f"'{ch}' opens: push it."
        else:
            top = stack.pop() if stack else None
            note = f"'{ch}' closes: pop '{top}', which matches." if top == pairs[ch] else f"'{ch}' does not match."
        steps.append({"arrays": {"stack": stack[:] or [None]}, "highlight": {"s": [i]}, "note": note})
    steps.append({"arrays": {"stack": stack[:] or [None]}, "note": "End: the stack is empty, so every bracket matched."
                  if not stack else "End: unclosed brackets remain."})
    return {"caption": "The most recent unmatched opener is always on top.",
            "arrays": [{"name": "s", "values": list(s)}, {"name": "stack", "values": [None], "showIndex": False}],
            "steps": steps}


# --8<-- [start:rpn]
def eval_rpn(tokens: list[str]) -> int:
    """Evaluate reverse Polish notation; division truncates toward zero."""
    stack = []
    for tok in tokens:
        if tok in {"+", "-", "*", "/"}:
            b = stack.pop()  # the right operand is on top
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # truncate toward zero, not floor
        else:
            stack.append(int(tok))
    return stack[0]
# --8<-- [end:rpn]


# --8<-- [start:min-stack]
class MinStack:
    def __init__(self) -> None:
        self.items = []  # pairs (value, minimum of the stack up to here)

    def push(self, x: int) -> None:
        low = min(x, self.items[-1][1]) if self.items else x
        self.items.append((x, low))

    def pop(self) -> None:
        self.items.pop()

    def top(self) -> int:
        return self.items[-1][0]

    def get_min(self) -> int:
        return self.items[-1][1]
# --8<-- [end:min-stack]


# --8<-- [start:queue-two-stacks]
class QueueWithTwoStacks:
    def __init__(self) -> None:
        self.inbox, self.outbox = [], []

    def push(self, x) -> None:
        self.inbox.append(x)

    def pop(self):
        self._refill()
        return self.outbox.pop()

    def peek(self):
        self._refill()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox

    def _refill(self) -> None:
        if not self.outbox:  # only when empty: each item moves once
            while self.inbox:
                self.outbox.append(self.inbox.pop())
# --8<-- [end:queue-two-stacks]


# --8<-- [start:next-greater]
def next_greater(nums: list[int]) -> list[int]:
    """answer[i] = first value to the right of i that is larger than nums[i], or -1."""
    answer = [-1] * len(nums)
    stack = []  # indices still waiting for a larger value; their values decrease
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            answer[stack.pop()] = x  # x is the first larger value for that index
        stack.append(i)
    return answer
# --8<-- [end:next-greater]


def trace_next_greater(nums: list[int]) -> dict:
    answer, stack, steps = [-1] * len(nums), [], []
    for i, x in enumerate(nums):
        resolved = []
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            answer[j] = x
            resolved.append(j)
        stack.append(i)
        note = f"Read {x}. "
        note += (f"It is the next greater value for index {', '.join(map(str, resolved))}: pop and record. "
                 if resolved else "Nothing waiting is smaller. ")
        note += f"Push index {i}."
        steps.append({"arrays": {"answer": answer[:], "stack (values)": [nums[j] for j in stack]},
                      "highlight": {"nums": [i], "answer": resolved}, "note": note})
    return {"caption": "The stack holds values still waiting for something larger; they decrease from bottom to top.",
            "arrays": [{"name": "nums", "values": nums}, {"name": "answer", "values": answer},
                       {"name": "stack (values)", "values": [], "showIndex": False}], "steps": steps}


# --8<-- [start:daily-temperatures]
def days_until_warmer(temps: list[int]) -> list[int]:
    wait = [0] * len(temps)
    stack = []  # indices of days with no warmer day found yet
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            wait[j] = i - j
        stack.append(i)
    return wait
# --8<-- [end:daily-temperatures]


# --8<-- [start:histogram]
def largest_rectangle(heights: list[int]) -> int:
    best = 0
    stack = []  # indices with increasing heights
    for i, h in enumerate(heights + [0]):  # the final 0 empties the stack
        while stack and heights[stack[-1]] >= h:
            j = stack.pop()
            left = stack[-1] + 1 if stack else 0  # bar j extends left to here
            best = max(best, heights[j] * (i - left))  # ...and right up to i - 1
        stack.append(i)
    return best
# --8<-- [end:histogram]


# --8<-- [start:window-max]
def window_maximums(nums: list[int], k: int) -> list[int]:
    """Maximum of every window of size k."""
    dq = deque()  # indices; their values decrease from front to back
    result = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()  # smaller values can never be a maximum again
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()  # the front has slid out of the window
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
# --8<-- [end:window-max]


def trace_window_max(nums: list[int], k: int) -> dict:
    dq, steps = deque(), []
    for i, x in enumerate(nums):
        dropped = []
        while dq and nums[dq[-1]] <= x:
            dropped.append(nums[dq.pop()])
        dq.append(i)
        expired = None
        if dq[0] <= i - k:
            expired = nums[dq.popleft()]
        note = f"Read {x}."
        if dropped:
            note += f" Drop {', '.join(map(str, dropped))} from the back: smaller and older, never a maximum again."
        if expired is not None:
            note += f" {expired} left the window: drop it from the front."
        if i >= k - 1:
            note += f" Window maximum = {nums[dq[0]]}."
        steps.append({"arrays": {"deque (values)": [nums[j] for j in dq]},
                      "window": {"nums": [max(0, i - k + 1), i]}, "highlight": {"nums": [dq[0]]}, "note": note})
    return {"caption": f"Window size {k}. The deque keeps candidates in decreasing order; the front is the maximum.",
            "arrays": [{"name": "nums", "values": nums}, {"name": "deque (values)", "values": [], "showIndex": False}],
            "steps": steps}


TRACES = {
    "brackets": lambda: trace_brackets("{[()()]}"),
    "next-greater": lambda: trace_next_greater([2, 1, 2, 4, 3, 1, 5]),
    "window-max": lambda: trace_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3),
}
