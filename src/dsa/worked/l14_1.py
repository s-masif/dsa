"""Lesson 14.1 worked problems: recursion and the call stack."""
from dsa.u11_linked_lists import ListNode, from_list, to_list
from dsa.u14_recursion import fib_memo, power
from dsa.worked import lc


def _fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


lc(509, brute=_fib_loop, gen=lambda rng: {"n": rng.randint(0, 30)})(fib_memo)


# --8<-- [start:lc50]
def my_pow(x: float, n: int) -> float:
    if n < 0:
        return 1 / power(x, -n)   # x to the power -n is 1 / x to the power n
    return power(x, n)            # the halving recursion: O(log n) multiplications
# --8<-- [end:lc50]


def _gen_pow(rng):
    return {"x": rng.choice([0.5, 1.5, 2.0, -2.0, 1.1, -0.9]), "n": rng.randint(-12, 12)}


lc(50, compare="float", brute=lambda x, n: x ** n, gen=_gen_pow)(my_pow)


# --8<-- [start:lc24]
def swap_pairs(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head                       # zero or one node: nothing to swap
    second = head.next
    head.next = swap_pairs(second.next)   # trust the recursion to swap everything after this pair
    second.next = head                    # then swap this pair
    return second                         # the second node is the new front
# --8<-- [end:lc24]


def _swap_brute(head):
    v = to_list(head)
    for i in range(0, len(v) - 1, 2):
        v[i], v[i + 1] = v[i + 1], v[i]
    return from_list(v)


lc(24, args={"head": "list_node"}, result="list_node", brute=_swap_brute,
   gen=lambda rng: {"head": [rng.randint(0, 9) for _ in range(rng.randint(0, 9))]})(swap_pairs)
