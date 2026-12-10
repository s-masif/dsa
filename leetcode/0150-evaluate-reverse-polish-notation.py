"""LeetCode 150. Evaluate Reverse Polish Notation (Medium)
https://leetcode.com/problems/evaluate-reverse-polish-notation/

Explained in lesson 10.1: https://s-masif.github.io/dsa/core/stacks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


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


class Solution:
    def evalRPN(self, tokens):
        return eval_rpn(tokens=tokens)
