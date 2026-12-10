"""LeetCode 138. Copy List with Random Pointer (Medium)
https://leetcode.com/problems/copy-list-with-random-pointer/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines Node itself, so the file doesn't.
"""


def copy_random_list(head: Node | None) -> Node | None:
    # 1. put a copy right after every node: A -> A' -> B -> B' -> ...
    node = head
    while node:
        node.next = Node(node.val, node.next)
        node = node.next.next
    # 2. each copy's random is the node right after the original's random
    node = head
    while node:
        if node.random:
            node.next.random = node.random.next
        node = node.next.next
    # 3. unzip the two lists, restoring the original
    dummy = tail = Node(0)
    node = head
    while node:
        copy = node.next
        node.next = copy.next
        tail.next = tail = copy
        node = node.next
    return dummy.next


class Solution:
    def copyRandomList(self, head):
        return copy_random_list(head=head)
