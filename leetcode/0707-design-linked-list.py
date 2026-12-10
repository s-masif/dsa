"""LeetCode 707. Design Linked List (Medium)
https://leetcode.com/problems/design-linked-list/

Explained in lesson 11.1: https://s-masif.github.io/dsa/core/linked-lists/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


class MyLinkedList:
    def __init__(self) -> None:
        self.dummy = ListNode()           # sits before position 0, so every change has a node before it
        self.size = 0

    def _before(self, index: int) -> ListNode:
        node = self.dummy                 # walk to the node just before position `index`
        for _ in range(index):
            node = node.next
        return node

    def get(self, index: int) -> int:
        if not 0 <= index < self.size:
            return -1
        return self._before(index).next.val

    def add_at_head(self, val: int) -> None:
        self.add_at_index(0, val)

    def add_at_tail(self, val: int) -> None:
        self.add_at_index(self.size, val)

    def add_at_index(self, index: int, val: int) -> None:
        if not 0 <= index <= self.size:   # index == size means "append"
            return
        prev = self._before(index)
        prev.next = ListNode(val, prev.next)   # the new node points at the old next first
        self.size += 1

    def delete_at_index(self, index: int) -> None:
        if not 0 <= index < self.size:
            return
        prev = self._before(index)
        prev.next = prev.next.next
        self.size -= 1


MyLinkedList.addAtHead = MyLinkedList.add_at_head
MyLinkedList.addAtIndex = MyLinkedList.add_at_index
MyLinkedList.addAtTail = MyLinkedList.add_at_tail
MyLinkedList.deleteAtIndex = MyLinkedList.delete_at_index
