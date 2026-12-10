"""LeetCode 234. Palindrome Linked List (Easy)
https://leetcode.com/problems/palindrome-linked-list/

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


def is_palindrome(head: ListNode | None) -> bool:
    # 1. find the middle (for an odd length, the exact middle node)
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    # 2. reverse the second half, starting at the middle
    prev = None
    while slow:
        slow.next, prev, slow = prev, slow, slow.next
    # 3. compare the first half with the reversed second half
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left, right = left.next, right.next
    return True


class Solution:
    def isPalindrome(self, head):
        return is_palindrome(head=head)
