"""LeetCode 24. Swap Nodes in Pairs (Medium)
https://leetcode.com/problems/swap-nodes-in-pairs/

Explained in lesson 14.1: https://s-masif.github.io/dsa/recursion/recursion/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def swap_pairs(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head                       # zero or one node: nothing to swap
    second = head.next
    head.next = swap_pairs(second.next)   # trust the recursion to swap everything after this pair
    second.next = head                    # then swap this pair
    return second                         # the second node is the new front


class Solution:
    def swapPairs(self, head):
        return swap_pairs(head=head)
