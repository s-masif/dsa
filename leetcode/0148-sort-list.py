"""LeetCode 148. Sort List (Medium)
https://leetcode.com/problems/sort-list/

Explained in lesson 15.1: https://s-masif.github.io/dsa/recursion/merge-sort/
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


def sort_list(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head                         # 0 or 1 node: already sorted
    slow, fast = head, head.next            # find the end of the first half
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None     # cut the list in two
    return merge_sorted(sort_list(head), sort_list(second))   # lesson 11.2's merge


class Solution:
    def sortList(self, head):
        return sort_list(head=head)
