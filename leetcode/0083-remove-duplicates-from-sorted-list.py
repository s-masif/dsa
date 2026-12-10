"""LeetCode 83. Remove Duplicates from Sorted List (Easy)
https://leetcode.com/problems/remove-duplicates-from-sorted-list/

Explained in lesson 11.1: https://s-masif.github.io/dsa/core/linked-lists/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def delete_duplicates(head: ListNode | None) -> ListNode | None:
    node = head
    while node and node.next:
        if node.next.val == node.val:
            node.next = node.next.next    # skip the copy; stay here, the new next may be a copy too
        else:
            node = node.next
    return head                           # the head itself is never removed, so no dummy is needed


class Solution:
    def deleteDuplicates(self, head):
        return delete_duplicates(head=head)
