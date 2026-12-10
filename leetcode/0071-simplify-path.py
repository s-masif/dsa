"""LeetCode 71. Simplify Path (Medium)
https://leetcode.com/problems/simplify-path/

Explained in lesson 10.1: https://s-masif.github.io/dsa/core/stacks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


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


class Solution:
    def simplifyPath(self, path):
        return simplify_path(path=path)
