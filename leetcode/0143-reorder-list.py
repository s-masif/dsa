"""LeetCode 143. Reorder List (Medium)
https://leetcode.com/problems/reorder-list/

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


def reverse(head: ListNode | None) -> ListNode | None:
    prev = None
    current = head
    while current:
        following = current.next  # save before we overwrite it
        current.next = prev  # turn this arrow around
        prev = current
        current = following
    return prev  # the old tail is the new head


def reorder_list(head: ListNode | None) -> None:
    if head is None:
        return
    # 1. cut the list after its first half (for an odd length, the first half keeps the middle)
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None
    # 2. reverse the second half
    prev = None
    while second:
        second.next, prev, second = prev, second, second.next
    # 3. weave: one from the front half, one from the reversed back half, and so on
    first, second = head, prev
    while second:
        after_first, after_second = first.next, second.next
        first.next, second.next = second, after_first
        first, second = after_first, after_second


class Solution:
    def reorderList(self, head):
        return reorder_list(head=head)
