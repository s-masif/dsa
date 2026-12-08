"""Lesson 11.1 worked problems: linked lists."""
from dsa.u11_linked_lists import ListNode, delete_all, from_list, to_list
from dsa.worked import lc


def _gen_list_val(rng):
    return {"head": [rng.randint(1, 4) for _ in range(rng.randint(0, 8))], "val": rng.randint(1, 4)}


def remove_elements(head: ListNode | None, val: int) -> ListNode | None:
    return delete_all(head, val)


lc(203, args={"head": "list_node"}, result="list_node",
   brute=lambda head, val: from_list([v for v in to_list(head) if v != val]), gen=_gen_list_val)(remove_elements)


# --8<-- [start:lc83]
def delete_duplicates(head: ListNode | None) -> ListNode | None:
    node = head
    while node and node.next:
        if node.next.val == node.val:
            node.next = node.next.next    # skip the copy; stay here, the new next may be a copy too
        else:
            node = node.next
    return head                           # the head itself is never removed, so no dummy is needed
# --8<-- [end:lc83]


def _dedupe_brute(head):
    values = to_list(head)
    return from_list([v for i, v in enumerate(values) if i == 0 or v != values[i - 1]])


lc(83, args={"head": "list_node"}, result="list_node", brute=_dedupe_brute,
   gen=lambda rng: {"head": sorted(rng.randint(0, 4) for _ in range(rng.randint(0, 9)))})(delete_duplicates)


# --8<-- [start:lc707]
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
# --8<-- [end:lc707]


class _ListBrute:
    def __init__(self):
        self.items = []

    def get(self, index):
        return self.items[index] if 0 <= index < len(self.items) else -1

    def add_at_head(self, val):
        self.items.insert(0, val)

    def add_at_tail(self, val):
        self.items.append(val)

    def add_at_index(self, index, val):
        if 0 <= index <= len(self.items):
            self.items.insert(index, val)

    def delete_at_index(self, index):
        if 0 <= index < len(self.items):
            del self.items[index]


def _gen_list_ops(rng):
    ops, args = ["MyLinkedList"], [[]]
    for _ in range(rng.randint(1, 20)):
        op = rng.choice(["get", "addAtHead", "addAtTail", "addAtIndex", "deleteAtIndex"])
        ops.append(op)
        if op in ("addAtHead", "addAtTail"):
            args.append([rng.randint(0, 9)])
        elif op == "addAtIndex":
            args.append([rng.randint(0, 6), rng.randint(0, 9)])
        else:
            args.append([rng.randint(0, 6)])
    return ops, args


lc(707, compare="design", brute=_ListBrute, gen=_gen_list_ops)(MyLinkedList)
