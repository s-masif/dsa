"""LeetCode 203. Remove Linked List Elements (Easy)
https://leetcode.com/problems/remove-linked-list-elements/

Explained in lesson 11.1: https://s-masif.github.io/dsa/core/linked-lists/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


def delete_all(head: ListNode | None, target) -> ListNode | None:
    dummy = ListNode(next=head)  # a node before the head: no special case for deleting the head
    prev = dummy
    while prev.next:
        if prev.next.val == target:
            prev.next = prev.next.next  # unlink the node
        else:
            prev = prev.next
    return dummy.next


def remove_elements(head: ListNode | None, val: int) -> ListNode | None:
    return delete_all(head, val)


class Solution:
    def removeElements(self, head, val):
        return remove_elements(head=head, val=val)
