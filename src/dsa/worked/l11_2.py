"""Lesson 11.2 worked problems: linked-list techniques."""
from dsa.u06_two_pointers import find_duplicate
from dsa.u11_linked_lists import (ListNode, cycle_start, from_list, has_cycle, merge_sorted, middle,
                                  remove_nth_from_end, reverse, to_list)
from dsa.worked import lc


def _gen_head(rng, low=0, high=6, min_len=0):
    return {"head": [rng.randint(low, high) for _ in range(rng.randint(min_len, 8))]}


lc(206, args={"head": "list_node"}, result="list_node", brute=lambda head: from_list(to_list(head)[::-1]),
   gen=_gen_head)(reverse)


def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    return merge_sorted(list1, list2)


lc(21, args={"list1": "list_node", "list2": "list_node"}, result="list_node",
   brute=lambda list1, list2: from_list(sorted(to_list(list1) + to_list(list2))),
   gen=lambda rng: {"list1": sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 5))),
                    "list2": sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 5)))})(merge_two_lists)


def _middle_brute(head):
    nodes = []
    while head:
        nodes.append(head)
        head = head.next
    return nodes[len(nodes) // 2]


lc(876, args={"head": "list_node"}, result="list_node", brute=_middle_brute,
   gen=lambda rng: _gen_head(rng, min_len=1))(middle)


def _with_cycle(values, pos):
    """Build LeetCode's cycle input: the tail links back to the node at `pos` (-1 = no cycle)."""
    head = from_list(values)
    nodes, node = [], head
    while node:
        nodes.append(node)
        node = node.next
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return head, nodes


def has_cycle_input(head: list, pos: int) -> bool:
    return has_cycle(_with_cycle(head, pos)[0])


def _gen_cycle(rng):
    n = rng.randint(0, 8)
    return {"head": [rng.randint(0, 9) for _ in range(n)], "pos": rng.randint(-1, n - 1) if n else -1}


lc(141, brute=lambda head, pos: pos >= 0, gen=_gen_cycle)(has_cycle_input)


def cycle_start_input(head: list, pos: int) -> str:
    """LeetCode prints the answer as 'tail connects to node index pos'; we compare the index found."""
    start, nodes = _with_cycle(head, pos)
    found = cycle_start(start)
    return "no cycle" if found is None else f"tail connects to node index {nodes.index(found)}"


lc(142, brute=lambda head, pos: "no cycle" if pos < 0 else f"tail connects to node index {pos}",
   gen=_gen_cycle, examples=False,
   note="the statement prints the answer as a sentence; the random tests check every cycle position")(cycle_start_input)


def _remove_nth_brute(head, n):
    values = to_list(head)
    del values[len(values) - n]
    return from_list(values)


def _gen_nth(rng):
    values = [rng.randint(0, 9) for _ in range(rng.randint(1, 8))]
    return {"head": values, "n": rng.randint(1, len(values))}


lc(19, args={"head": "list_node"}, result="list_node", brute=_remove_nth_brute, gen=_gen_nth)(remove_nth_from_end)


def _dup_gen(rng):
    n = rng.randint(1, 8)
    nums = list(range(1, n + 1)) + [rng.randint(1, n)]
    for i in rng.sample(range(n + 1), rng.randint(0, n // 2)):
        nums[i] = nums[-1]     # the duplicate may appear many times
    rng.shuffle(nums)
    return {"nums": nums}


lc(287, brute=lambda nums: next(v for v in nums if nums.count(v) > 1), gen=_dup_gen)(find_duplicate)


# --8<-- [start:lc234]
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
# --8<-- [end:lc234]


lc(234, args={"head": "list_node"}, brute=lambda head: to_list(head) == to_list(head)[::-1],
   gen=lambda rng: _gen_head(rng, 1, 2, min_len=1))(is_palindrome)


# --8<-- [start:lc143]
def reorder_list(head: ListNode | None) -> None:
    if head is None:
        return
    # 1. cut the list after its first half (for an odd length, the first half keeps the middle)
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None
    # 2. reverse the second half
    prev = None
    while second:
        second.next, prev, second = prev, second, second.next
    # 3. weave: one from the front half, one from the reversed back half, and so on
    first, second = head, prev
    while second:
        after_first, after_second = first.next, second.next
        first.next, second.next = second, after_first
        first, second = after_first, after_second
# --8<-- [end:lc143]


def _reorder_brute(head):
    values = to_list(head)
    order = []
    i, j = 0, len(values) - 1
    while i <= j:
        order.append(values[i])
        if i != j:
            order.append(values[j])
        i, j = i + 1, j - 1
    node = head
    for v in order:
        node.val = v
        node = node.next


lc(143, args={"head": "list_node"}, result="arg:head", brute=_reorder_brute,
   gen=lambda rng: _gen_head(rng, min_len=1))(reorder_list)
