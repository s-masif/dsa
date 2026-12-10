"""LeetCode 721. Accounts Merge (Medium)
https://leetcode.com/problems/accounts-merge/

Explained in lesson 23.1: https://s-masif.github.io/dsa/graphs/union-find/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class DisjointSets:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))  # each node starts as its own set
        self.size = [1] * n

    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # path compression: point everything at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets of a and b. False if they were already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:  # union by size: small tree under big tree
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    sets = DisjointSets(len(accounts))
    owner = {}                               # email -> first account that listed it
    for i, account in enumerate(accounts):
        for email in account[1:]:
            if email in owner:
                sets.union(i, owner[email])  # a shared email means the same person
            else:
                owner[email] = i
    emails_of = {}                           # group root -> all its emails
    for email, i in owner.items():
        emails_of.setdefault(sets.find(i), []).append(email)
    return [[accounts[root][0]] + sorted(emails) for root, emails in emails_of.items()]


class Solution:
    def accountsMerge(self, accounts):
        return accounts_merge(accounts=accounts)
