"""LeetCode 876. Middle of the Linked List (Easy)
https://leetcode.com/problems/middle-of-the-linked-list/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def middle(head: ListNode | None) -> ListNode | None:
    """Middle node; for an even length, the second of the two middle nodes."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next  # one step
        fast = fast.next.next  # two steps
    return slow


class Solution:
    def middleNode(self, head):
        return middle(head=head)
