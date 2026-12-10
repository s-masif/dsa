"""LeetCode 211. Design Add and Search Words Data Structure (Medium)
https://leetcode.com/problems/design-add-and-search-words-data-structure/

Explained in lesson 20.1: https://s-masif.github.io/dsa/trees/tries/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class WordDictionary:
    def __init__(self) -> None:
        self.root = {}

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        def match(node: dict, i: int) -> bool:
            if i == len(word):
                return "$" in node
            ch = word[i]
            if ch == ".":                     # a wildcard: try every child
                return any(match(child, i + 1) for key, child in node.items() if key != "$")
            return ch in node and match(node[ch], i + 1)
        return match(self.root, 0)


WordDictionary.addWord = WordDictionary.add_word
