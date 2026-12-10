"""LeetCode 19. Remove Nth Node From End of List (Medium)
https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(next=head)
    lead = trail = dummy
    for _ in range(n + 1):  # open a gap of n nodes between them
        lead = lead.next
    while lead:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next  # trail is just before the node to remove
    return dummy.next


class Solution:
    def removeNthFromEnd(self, head, n):
        return remove_nth_from_end(head=head, n=n)
