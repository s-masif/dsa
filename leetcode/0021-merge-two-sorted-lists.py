"""LeetCode 21. Merge Two Sorted Lists (Easy)
https://leetcode.com/problems/merge-two-sorted-lists/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def merge_sorted(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    while a and b:
        if a.val <= b.val:  # <= keeps equal items from a first (stable)
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b  # attach whatever remains
    return dummy.next


def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    return merge_sorted(list1, list2)


class Solution:
    def mergeTwoLists(self, list1, list2):
        return merge_two_lists(list1=list1, list2=list2)
