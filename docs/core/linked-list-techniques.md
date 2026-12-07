# 11.2 Linked-list techniques

*Core · about 45 minutes · builds on [11.1](linked-lists.md), [6.2](two-pointers-same-direction.md)*

**You already know** how to walk a linked list, unlink nodes, and use a dummy node.

**After this lesson you'll be able to** reverse a linked list, merge two sorted ones, and use two pointers to find the middle,
spot a loop, find where it starts, and remove the n-th node from the end. All in one pass and with no extra memory.

## Reversal: turn every arrow around

Walk the list once with three references: `prev` (already reversed part), `current`, and `following` (saved before
we change `current.next`).

<div class="stepper" data-trace="reverse-list"></div>

```python
--8<-- "dsa/u11_linked_lists.py:reverse"
```

**Invariant:** `prev` is the head of the reversed version of the nodes already visited, and `current` is the head of
the part not yet visited. When `current` is `None`, `prev` is the whole list reversed. **O(n) time, O(1) space.**

## Merging two sorted lists

The same-direction two-pointer idea from lesson 6.2: repeatedly attach the smaller front node to a growing result.

```python
--8<-- "dsa/u11_linked_lists.py:merge"
```

The dummy node again avoids a special case for the first attached node. When one list runs out, the rest of the other
is already sorted and can be attached in one step.

## Fast and slow pointers

Move `slow` one step and `fast` two steps at a time.

### Finding the middle

When `fast` reaches the end, `slow` has gone half as far: it's at the middle.

```python
--8<-- "dsa/u11_linked_lists.py:middle"
```

### Detecting a cycle

If the list loops back on itself, `fast` never reaches `None`. Once both are inside the loop, `fast` gains one node
on `slow` per step, so the gap shrinks by one each step and they must meet.

```python
--8<-- "dsa/u11_linked_lists.py:has-cycle"
```

### Where does the cycle start?

Let **a** be the number of steps from the head to the cycle's first node, **c** the cycle length, and suppose they
meet **b** steps into the cycle. `slow` has walked a + b steps and `fast` twice that. The extra a + b steps that
`fast` walked are whole laps, so a + b is a multiple of c. Therefore walking **a more steps from the meeting point
lands exactly on the cycle start** (b + a completes whole laps). And a steps from the head also land there. So restart
one pointer at the head and move both one step at a time: they meet at the start.

```python
--8<-- "dsa/u11_linked_lists.py:cycle-start"
```

We checked every cycle position for lists of up to 11 nodes.

This also solves an array puzzle: **find the duplicate** in n + 1 values from 1..n without modifying the array and in
O(1) space. Treat each value as a "next" pointer, `i → nums[i]`. Two indices point to the duplicated value, so the
path enters a cycle exactly there.

```python
--8<-- "dsa/u06_two_pointers.py:has-cycle-array"
```

## A fixed gap: n-th node from the end

Move `lead` n + 1 steps ahead of `trail` (both starting at a dummy), then move both until `lead` falls off the end.
`trail` is then just before the node to remove, all in one pass.

```python
--8<-- "dsa/u11_linked_lists.py:remove-nth"
```

## Common mistakes

| Mistake | Effect |
| --- | --- |
| `while fast.next and fast:` | Crashes when `fast` is `None`: check `fast` first |
| Comparing nodes with `==` in cycle detection | Works here, but `is` states the intent: same node |
| Gap of n instead of n + 1 when removing from the end | `trail` lands on the node instead of before it |
| Forgetting to save `current.next` during reversal | The rest of the list is lost |

## When to reach for it

- "**Reverse**" a list or part of it; "**reorder**" (find middle, reverse second half, merge).
- "**Cycle**", "**loop**", "**middle**", "**k-th from the end**": fast/slow or fixed-gap pointers.
- "**Merge** sorted lists": attach the smaller head repeatedly (k lists: lesson 19.2).

## Practice

--8<-- "practice-11.2.md"

## Quick check

??? question "Why must the fast and slow pointers meet if there's a cycle?"
    Once both are in the cycle, the distance from slow to fast (measured along the cycle) changes by one each step,
    so it reaches zero within c steps.

??? question "For a list of length 6, which node does `middle` return?"
    The fourth node (index 3), the second of the two middle nodes.

<div class="done-box" data-lesson="11.2"></div>
