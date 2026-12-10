"""LeetCode 208. Implement Trie (Prefix Tree) (Medium)
https://leetcode.com/problems/implement-trie-prefix-tree/

Explained in lesson 20.1: https://s-masif.github.io/dsa/trees/tries/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class Trie:
    def __init__(self) -> None:
        self.root = {}  # each node is a dict: character -> child node

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})  # follow the edge, creating it if missing
        node["$"] = True  # marks "a word ends here"

    def _walk(self, text: str):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "$" in node

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


Trie.startsWith = Trie.starts_with
