"""LeetCode 23. Merge k Sorted Lists (Hard)
https://leetcode.com/problems/merge-k-sorted-lists/

Explained in lesson 19.2: https://s-masif.github.io/dsa/trees/heap-patterns/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
LeetCode defines ListNode itself, so the file doesn't.
"""


import heapq


def from_list(values: list) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]   # i breaks ties: nodes can't be compared
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)        # the smallest front node of all the lists
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))   # its successor becomes that list's front
    return dummy.next


def merge_k_from_lists(lists: list[list[int]]) -> list[int]:
    """Test adapter: LeetCode writes the input as a list of lists."""
    head = merge_k_lists([from_list(v) for v in lists])
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution:
    def mergeKLists(self, lists):
        return merge_k_from_lists(lists=lists)
