"""Lesson 10.1 worked problems: stacks."""
import posixpath
import re

from dsa.u10_stacks import MinStack, eval_rpn, valid_brackets
from dsa.worked import lc


def _brackets_brute(s):
    while any(p in s for p in ("()", "[]", "{}")):
        for p in ("()", "[]", "{}"):
            s = s.replace(p, "")
    return s == ""


lc(20, brute=_brackets_brute,
   gen=lambda rng: {"s": "".join(rng.choice("()[]{}") for _ in range(rng.randint(1, 8)))})(valid_brackets)


def _rpn_gen(rng):
    tokens, depth = [], 0
    for _ in range(rng.randint(1, 9)):
        if depth >= 2 and rng.random() < 0.5:
            tokens.append(rng.choice("+-*/"))
            depth -= 1
        else:
            tokens.append(str(rng.choice([v for v in range(-9, 10) if v])))
            depth += 1
    while depth > 1:
        tokens.append(rng.choice("+-*"))
        depth -= 1
    return {"tokens": tokens}


def _rpn_brute(tokens):
    def build(i):  # read the expression backwards: the last token is the top operator
        t = tokens[i]
        if t not in "+-*/" or len(t) > 1:
            return int(t), i - 1
        right, j = build(i - 1)
        left, k = build(j)
        if t == "/":
            return int(left / right) if right else 0, k
        return {"+": left + right, "-": left - right, "*": left * right}[t], k
    return build(len(tokens) - 1)[0]


def _safe_rpn_gen(rng):  # avoid dividing by zero, which LeetCode's inputs never do
    while True:
        kw = _rpn_gen(rng)
        try:
            eval_rpn(kw["tokens"])
            return kw
        except ZeroDivisionError:
            continue


lc(150, brute=_rpn_brute, gen=_safe_rpn_gen)(eval_rpn)


class _MinStackBrute:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        self.items.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return min(self.items)


def _gen_min_stack_ops(rng):
    ops, args, size = ["MinStack"], [[]], 0
    for _ in range(rng.randint(1, 15)):
        if size and rng.random() < 0.5:
            op = rng.choice(["pop", "top", "getMin"])
            ops.append(op)
            args.append([])
            size -= op == "pop"
        else:
            ops.append("push")
            args.append([rng.randint(-5, 5)])
            size += 1
    return ops, args


lc(155, compare="design", brute=_MinStackBrute, gen=_gen_min_stack_ops)(MinStack)


# --8<-- [start:lc71]
def simplify_path(path: str) -> str:
    folders = []                      # the stack: the folders we are currently inside
    for part in path.split("/"):      # "//" and a trailing "/" give empty parts
        if part == "" or part == ".":
            continue                  # nothing to do
        if part == "..":
            if folders:
                folders.pop()         # go up one level (staying put at the root)
        else:
            folders.append(part)      # go down into a folder (this includes names like "...")
    return "/" + "/".join(folders)
# --8<-- [end:lc71]


def _gen_path(rng):
    parts = [rng.choice(["a", "b", ".", "..", "...", ""]) for _ in range(rng.randint(1, 6))]
    path = "/" + "/".join(parts)
    if path.startswith("//") and not path.startswith("///"):
        path = "/" + path  # normpath keeps exactly two leading slashes, a POSIX corner LeetCode doesn't have
    return {"path": path}


lc(71, brute=lambda path: posixpath.normpath(path), gen=_gen_path)(simplify_path)


def _decode_brute(s):
    inner = re.compile(r"(\d+)\[([a-z]*)\]")
    while "[" in s:
        s = inner.sub(lambda m: m.group(2) * int(m.group(1)), s)
    return s


# --8<-- [start:lc394]
def decode_string(s: str) -> str:
    stack = []                        # (text built before this "[", repeat count) for each open bracket
    current, number = "", 0
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)        # counts can have several digits, like "12[a]"
        elif ch == "[":
            stack.append((current, number))       # put the outer work aside
            current, number = "", 0
        elif ch == "]":
            before, times = stack.pop()
            current = before + current * times    # finish this bracket and return to the outer text
        else:
            current += ch
    return current
# --8<-- [end:lc394]


def _gen_encoded(rng):
    def piece(depth):
        out = []
        for _ in range(rng.randint(1, 3)):
            if depth < 2 and rng.random() < 0.4:
                out.append(f"{rng.randint(1, 3)}[{piece(depth + 1)}]")
            else:
                out.append(rng.choice("abc"))
        return "".join(out)
    return {"s": piece(0)}


lc(394, brute=_decode_brute, gen=_gen_encoded)(decode_string)
