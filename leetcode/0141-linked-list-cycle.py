"""LeetCode 141. Linked List Cycle (Easy)
https://leetcode.com/problems/linked-list-cycle/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # the fast pointer caught up from behind
            return True
    return False


class Solution:
    def hasCycle(self, head):
        return has_cycle(head=head)
