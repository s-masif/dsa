"""LeetCode 25. Reverse Nodes in k-Group (Hard)
https://leetcode.com/problems/reverse-nodes-in-k-group/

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


def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:
    dummy = ListNode(0, head)
    before = dummy                           # the node just before the next group
    while True:
        end = before
        for _ in range(k):                   # is there a full group of k left?
            end = end.next
            if end is None:
                return dummy.next
        first, after = before.next, end.next
        prev, node = after, first            # reverse the group, pointing its last node at `after`
        while node is not after:
            node.next, prev, node = prev, node, node.next
        before.next = end                    # the old end is the group's new front
        before = first                       # the old front is now the group's last node


class Solution:
    def reverseKGroup(self, head, k):
        return reverse_k_group(head=head, k=k)
