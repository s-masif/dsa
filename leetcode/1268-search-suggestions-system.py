"""LeetCode 1268. Search Suggestions System (Medium)
https://leetcode.com/problems/search-suggestions-system/

Explained in lesson 20.1: https://s-masif.github.io/dsa/trees/tries/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def suggested_products(products: list[str], searchWord: str) -> list[list[str]]:  # noqa: N803
    root = {}
    for word in sorted(products):            # insert in sorted order, so each node's list is already sorted
        node = root
        for ch in word:
            node = node.setdefault(ch, {"#": []})
            if len(node["#"]) < 3:
                node["#"].append(word)       # the first three words through this node are its suggestions
    out, node = [], root
    for ch in searchWord:
        node = node.get(ch) if node else None   # once a prefix is missing, every longer one is missing too
        out.append(node["#"] if node else [])
    return out


class Solution:
    def suggestedProducts(self, products, searchWord):
        return suggested_products(products=products, searchWord=searchWord)
