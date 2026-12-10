"""LeetCode 142. Linked List Cycle II (Medium)
https://leetcode.com/problems/linked-list-cycle-ii/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def cycle_start(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head  # restart one pointer from the head
            while slow is not fast:
                slow = slow.next  # both now move one step
                fast = fast.next
            return slow
    return None


class Solution:
    def detectCycle(self, head):
        return cycle_start(head=head)
