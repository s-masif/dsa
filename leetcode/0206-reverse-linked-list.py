"""LeetCode 206. Reverse Linked List (Easy)
https://leetcode.com/problems/reverse-linked-list/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def reverse(head: ListNode | None) -> ListNode | None:
    prev = None
    current = head
    while current:
        following = current.next  # save before we overwrite it
        current.next = prev  # turn this arrow around
        prev = current
        current = following
    return prev  # the old tail is the new head


class Solution:
    def reverseList(self, head):
        return reverse(head=head)
