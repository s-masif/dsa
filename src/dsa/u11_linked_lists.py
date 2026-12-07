"""Lessons 11.1 and 11.2: linked lists."""
from __future__ import annotations


# --8<-- [start:node]
class ListNode:
    def __init__(self, val=0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next  # reference to the following node, or None at the end


def from_list(values: list) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list:
    out = []
    while head:  # follow next until the end
        out.append(head.val)
        head = head.next
    return out
# --8<-- [end:node]


# --8<-- [start:delete-value]
def delete_all(head: ListNode | None, target) -> ListNode | None:
    dummy = ListNode(next=head)  # a node before the head: no special case for deleting the head
    prev = dummy
    while prev.next:
        if prev.next.val == target:
            prev.next = prev.next.next  # unlink the node
        else:
            prev = prev.next
    return dummy.next
# --8<-- [end:delete-value]


# --8<-- [start:reverse]
def reverse(head: ListNode | None) -> ListNode | None:
    prev = None
    current = head
    while current:
        following = current.next  # save before we overwrite it
        current.next = prev  # turn this arrow around
        prev = current
        current = following
    return prev  # the old tail is the new head
# --8<-- [end:reverse]


def trace_reverse(values: list) -> dict:
    n = len(values)
    nxt = list(range(1, n)) + [None]  # nxt[i] = index of following node
    steps = []

    def arrows():
        return [("→" + str(values[j])) if j is not None else "→None" for j in nxt]

    prev, cur = None, 0
    steps.append({"arrays": {"next": arrows()}, "pointers": {"current": ["nodes", 0]},
                  "note": "Every node points to the following one. prev = None, current = first node."})
    while cur is not None:
        following = nxt[cur]
        nxt[cur] = prev
        ptrs = {"current": ["nodes", cur]}
        if prev is not None:
            ptrs["prev"] = ["nodes", prev]
        steps.append({"arrays": {"next": arrows()}, "pointers": ptrs, "highlight": {"next": [cur]},
                      "note": f"Save following, then point node {values[cur]} back to "
                              f"{values[prev] if prev is not None else 'None'}. Move prev and current forward."})
        prev, cur = cur, following
    steps.append({"arrays": {"next": arrows()}, "pointers": {"new head": ["nodes", prev]},
                  "note": f"current is None. prev (node {values[prev]}) is the new head."})
    return {"caption": "Each node's next arrow is turned around, one node at a time.",
            "arrays": [{"name": "nodes", "values": values}, {"name": "next", "values": arrows()}], "steps": steps}


# --8<-- [start:merge]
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
# --8<-- [end:merge]


# --8<-- [start:middle]
def middle(head: ListNode | None) -> ListNode | None:
    """Middle node; for an even length, the second of the two middle nodes."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next  # one step
        fast = fast.next.next  # two steps
    return slow
# --8<-- [end:middle]


# --8<-- [start:has-cycle]
def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # the fast pointer caught up from behind
            return True
    return False
# --8<-- [end:has-cycle]


# --8<-- [start:cycle-start]
def cycle_start(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head  # restart one pointer from the head
            while slow is not fast:
                slow = slow.next  # both now move one step
                fast = fast.next
            return slow
    return None
# --8<-- [end:cycle-start]


# --8<-- [start:remove-nth]
def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(next=head)
    lead = trail = dummy
    for _ in range(n + 1):  # open a gap of n nodes between them
        lead = lead.next
    while lead:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next  # trail is just before the node to remove
    return dummy.next
# --8<-- [end:remove-nth]


TRACES = {"reverse-list": lambda: trace_reverse([1, 2, 3, 4])}
