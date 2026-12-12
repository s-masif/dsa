# 11.2 Linked-list techniques

*Core · about 75 minutes · builds on [6.2](two-pointers-same-direction.md), [11.1](linked-lists.md)*

Most linked-list interview problems are built from a small set of moves:

- reverse a list;
- merge two sorted lists;
- find the middle;
- detect a loop;
- keep two references a fixed distance apart.

Each move is only a few lines long. But each one has a detail that is easy to get wrong, and the harder problems simply combine two or three of them. So this
lesson takes the moves one at a time, explains why each one works, and then shows how they fit together in the worked problems.

Everything here runs in one or two passes and uses O(1) extra memory. That is the point of these techniques. You could copy everything into a Python list and
solve the problem there, but interviewers usually ask you not to. These moves are how you avoid it.

## Reversal: turn every arrow around

To reverse a list, walk it once, and point each node back at the node before it.

**The difficulty:** as soon as you change `current.next`, you lose your way to the rest of the list. So you need three references:

- `prev`: the head of the part that is already reversed;
- `current`: the node that you are turning around;
- `following`: the rest of the list, saved *before* `current.next` is overwritten.

<div class="stepper" data-trace="reverse-list"></div>

```python
--8<-- "dsa/u11_linked_lists.py:reverse"
```

A walk through 1 → 2 → 3:

| step | prev (reversed part) | current | rest of the list |
| --- | --- | --- | --- |
| start | None | 1 | 2 → 3 |
| after 1 | 1 | 2 | 3 |
| after 2 | 2 → 1 | 3 | (none) |
| after 3 | 3 → 2 → 1 | None | (none) |

**Why it is correct.** The loop keeps one promise: `prev` is the head of the reversed version of the nodes visited so far, and `current` is the head of the part not
visited yet. When `current` becomes `None`, everything has been visited. So `prev` is the head of the whole reversed list.

**Cost.** O(n) time and O(1) extra memory.

If you remember only one linked-list routine, make it this one. It appears inside half the problems that follow.

## Merging two sorted lists

Merging is the same-direction two-pointer idea from lesson 6.2, with one reference into each list. Repeat these steps:

1. Compare the two front nodes.
2. Attach the smaller one to the end of the result.
3. Move forward in the list that it came from.

```python
--8<-- "dsa/u11_linked_lists.py:merge"
```

Three details:

- **The dummy node** avoids a special case for the very first node of the result.
- **When one list runs out,** the rest of the other list is already sorted. So it can be attached in one step.
- **`<=`, not `<`,** takes equal values from the first list first. That keeps the merge *stable* (equal items keep their order). Stability is important in merge sort
  (lesson 15.1).

**Cost.** O(n + m) time, and no new nodes are created.

## Fast and slow pointers

Move one reference, `slow`, one step at a time. Move another, `fast`, two steps at a time. Several useful facts follow.

### Finding the middle

When `fast` reaches the end, `slow` has gone half as far. So `slow` is standing at the middle.

```python
--8<-- "dsa/u11_linked_lists.py:middle"
```

**For a list of even length, there are two middle nodes.** This version returns the second one. Some problems need the first one instead, for example when you split a
list into two halves and the first half may keep the extra node. Then start `fast` one step ahead, at `head.next`.

Decide which middle you need *before* you write the loop. Check with lists of length 1, 2, 3 and 4 by hand.

### Detecting a cycle

If the list loops back on itself, `fast` never reaches `None`. The two references just go round and round.

**Do they meet? Yes.** Here is why:

1. When both are inside the loop, measure the distance from `slow` forward to `fast`, along the loop.
2. At each step, `fast` moves two and `slow` moves one. So the distance becomes exactly one smaller.
3. It cannot jump over zero. So within one lap it reaches zero, and they meet.

```python
--8<-- "dsa/u11_linked_lists.py:has-cycle"
```

### Where does the cycle start?

This needs a little algebra. It is worth doing properly once. Define three numbers:

- a = the number of steps from the head to the first node of the cycle;
- c = the length of the cycle;
- b = the number of steps into the cycle where the two references meet.

**What we know at the meeting point.**

1. `slow` has walked a + b steps.
2. `fast` has walked twice as many: 2(a + b).
3. The extra a + b steps that `fast` walked were spent going round the loop. So a + b is a whole number of laps: a multiple of c.

**The trick.**

- From the meeting point (b steps into the cycle), walking a more steps takes you to b + a steps into the cycle. That is a whole number of laps, so it is the cycle's
  first node.
- Walking a steps from the head also takes you to the cycle's first node, by the definition of a.

So put one reference back at the head, leave the other at the meeting point, and move both one step at a time. They meet exactly at the start of the cycle.

```python
--8<-- "dsa/u11_linked_lists.py:cycle-start"
```

The tests check every possible cycle position, for lists of up to 11 nodes.

**The same idea solves a puzzle that does not look like a linked list.** You get n + 1 numbers from 1 to n, and exactly one value is repeated. Find it without changing the
list, with O(1) extra memory.

1. Treat each value as a "next" reference: `i → nums[i]`.
2. Two different positions point to the repeated value.
3. So if you follow the references from position 0, you enter a loop exactly at the repeated value.
4. So finding the start of that loop finds the duplicate.

```python
--8<-- "dsa/u06_two_pointers.py:has-cycle-array"
```

## A fixed gap: the n-th node from the end

To remove the n-th node from the end in one pass, open a gap between two references:

1. Start `lead` and `trail` at a dummy node before the head.
2. Move `lead` n + 1 steps ahead.
3. Move both together until `lead` falls off the end.

The gap stays fixed. So at the end, `trail` is exactly one node *before* the node to remove. That is where you need to be to unlink it.

```python
--8<-- "dsa/u11_linked_lists.py:remove-nth"
```

**The gap is n + 1, not n.** That is the detail to get right. With a gap of n, `trail` lands *on* the node instead of before it. The dummy node handles the case where the
node to remove is the head itself.

## The kinds of linked-list problems

With these moves, most problems fall into a few groups:

| Group | What it does | Examples |
| --- | --- | --- |
| Reversal | reverse all or part of a list, or reverse in groups | Reverse Linked List, Reverse Nodes in k-Group |
| Merging | combine sorted lists, two at a time or many at once (with a heap, lesson 19.2) | Merge Two Sorted Lists |
| Speed | fast and slow references find the middle, a loop, or the start of a loop | Linked List Cycle, Happy Number |
| Gap | a fixed distance between two references finds positions measured from the end | Remove Nth Node From End |
| Combination | chain several moves: find the middle, reverse the second half, then compare or weave the halves | Palindrome Linked List, Reorder List |

The worked problems below are mostly combinations, because that is where the real interview difficulty is.

## Spotting it in a problem

| Words in the problem | Move |
| --- | --- |
| "**reverse**" a list or part of it | reversal |
| "**cycle**", "**loop**", "**middle**", "**k-th from the end**" | fast and slow, or fixed gap |
| "**merge** sorted lists" | attach the smaller front node |
| compare or combine the **first half and the second half**, especially "**palindrome**" or "**reorder**" | middle plus reverse |

## Worked problems

### LeetCode 234 · Palindrome Linked List (Easy)

Given the head of a linked list, decide whether its values read the same forwards and backwards. The follow-up asks for O(n) time and O(1) extra memory.

**The easy answer** copies the values into a Python list and compares it with its reverse. That is O(n) time, but O(n) memory.

**To meet the follow-up,** combine moves:

1. Find the middle with fast and slow references.
2. Reverse the second half in place.
3. Walk the first half and the reversed second half together, comparing values. If every pair matches, the list is a palindrome.

```python
--8<-- "dsa/worked/l11_2.py:lc234"
```

**Odd and even lengths both work:**

- **Odd length:** `slow` stops on the exact middle node, and the reversed half starts there. So the middle node ends up at the end of the reversed half, and it is finally
  compared with itself, which always matches.
- **Even length:** the two halves have the same length. The comparison stops when the reversed half runs out.

The tests confirm both cases on random lists of 1s and 2s, which produce plenty of palindromes.

**Cost.** O(n) time and O(1) extra memory.

**One honest remark:** this solution changes the list. Good practice, and something an interviewer may ask about, is to reverse the second half back afterwards. Then the
caller gets the list back unchanged.

### LeetCode 143 · Reorder List (Medium)

Given a list L0 → L1 → … → Ln, reorder it in place to L0 → Ln → L1 → Ln−1 → L2 → …. For `[1,2,3,4,5]`, the result is `[1,5,2,4,3]`. You must change the links, not just
the values.

**Look at the target order.** It takes one node from the front, one from the back, one from the front, and so on. You cannot take from the back of a singly linked list
directly. But if the second half were reversed, "taking from the back" would become "taking from the front of the reversed half".

So the solution is three moves in a row:

1. Cut the list after its first half.
2. Reverse the second half.
3. Weave the two lists together, one node from each in turn.

```python
--8<-- "dsa/worked/l11_2.py:lc143"
```

**Three details:**

- **Which middle.** The middle-finding loop here starts `fast` at `head.next`. So for an odd length, the first half keeps the middle node, which the target order needs. In
  `[1,2,3,4,5]`, the halves are `[1,2,3]` and `[5,4]`.
- **The cut.** `slow.next = None` is necessary. Without it, the first half would still run into the second half, and the weave would create a loop.
- **The weave.** In the weaving loop, both "next" references are saved before any link changes. That is the same discipline as in reversal.

**Cost.** Each step is O(n), so the total is O(n) time and O(1) extra memory.

The tests compare the result with the target order calculated from a normal Python list.

### LeetCode 19 · Remove Nth Node From End of List (Medium)

Given the head of a list and a number n, remove the n-th node from the end and return the head. The follow-up asks for a single pass.

**The two-pass answer** counts the length L first, and then removes the (L − n)-th node from the front. That is fine, and worth mentioning.

**The one-pass answer** is the fixed-gap code shown earlier in this lesson.

What makes it a Medium is the edge cases. So walk through them out loud:

- **n equals the length.** The node to remove is the head. The dummy node makes that a normal unlink, because `trail` stays at the dummy.
- **The list has one node, and n is 1.** The result is an empty list. `dummy.next` is `None`, and that is what we return.

**Cost.** O(L) time, with O(1) extra memory.

The tests compare the function with deleting from a Python list, over every valid n, for random lists.

### LeetCode 202 · Happy Number (Easy)

Replace a number by the sum of the squares of its digits, and repeat. If you reach 1, the number is happy. Otherwise, the sequence goes round a cycle forever. Is n happy?

**There is no linked list in sight, but there is one in disguise:** each number points to exactly one "next" number. Either the chain reaches 1 (which points to itself), or
it enters a cycle. That is exactly the situation that fast and slow pointers handle.

A set of seen numbers also works, and it is just as good an answer. The pointer version uses O(1) memory.

```python
--8<-- "dsa/worked/l11_2.py:lc202"
```

**Why the sequence cannot grow forever:**

1. A number with d digits has a digit-square sum of at most 81d (each digit is at most 9, and 9² = 81).
2. When the number has four or more digits, 81d is smaller than the number itself.
3. So the values soon fall below 1,000. From a number below 1,000, the sum is at most 81 × 3 = 243, so they stay there.

The tests compare it with the set version, for random n up to a million.

### LeetCode 138 · Copy List with Random Pointer (Medium)

Each node has a `next` pointer and a `random` pointer. The `random` pointer can point to any node in the list, or to `None`. Return a *deep copy*: new nodes, with the same
shape of pointers among the copies.

**The straightforward answer** uses a dictionary from each old node to its copy:

1. one pass to make the copies;
2. a second pass to set `next` and `random` through the dictionary.

That is O(n) memory, and perfectly fine.

**The answer below avoids the dictionary by interleaving:**

1. Put each copy right after its original: A → A′ → B → B′.
2. Then the copy of `node.random` is simply `node.random.next`.
3. A last pass separates the two lists, and restores the original.

```python
--8<-- "dsa/worked/l11_2.py:lc138"
```

**Cost.** O(n) time, and O(1) extra memory beyond the copies.

LeetCode writes the lists as [value, random index] pairs. The tests build lists from those pairs, run the copy, and check three things: the copy has the same shape, every
copied node is new, and the original list is unchanged afterwards. They run the statement's examples and random lists.

### LeetCode 25 · Reverse Nodes in k-Group (Hard)

Reverse the list k nodes at a time. If fewer than k nodes are left at the end, leave them as they are. Change the links, not the values.

This is the reversal from the start of the lesson, applied to one group at a time, with careful reconnection. Keep `before`: the node just before the next group (a dummy at
first). For each group:

1. Check that k nodes exist. If not, stop.
2. Reverse the group, so that its first node points to whatever came after the group.
3. The old last node is now the group's new front, so `before.next` must point to it.
4. The old first node is now the group's tail. It becomes the next `before`.

```python
--8<-- "dsa/worked/l11_2.py:lc25"
```

**Cost.** Each node is visited twice: once to check that the group exists, and once to reverse it. So it is O(n) time and O(1) memory.

The tests compare it with reversing slices of a Python list.

## Mistakes people make

1. **Writing `while fast.next and fast:`.** It crashes when `fast` is `None`. Check `fast` first.
2. **Forgetting to save `current.next` during reversal.** That loses the rest of the list.
3. **Using a gap of n instead of n + 1** when removing from the end. That puts `trail` on the node, instead of before it.
4. **Not cutting the first half off before weaving.** That creates a loop.
5. **Mixing up which middle node your loop returns for even lengths.** That breaks the problems that split a list into halves.

## Practice

--8<-- "practice-11.2.md"

## Check yourself

??? question "Why must the fast and slow references meet if there's a cycle?"
    When both are in the cycle, the distance from slow forward to fast becomes exactly one smaller at each step. So it reaches zero within one lap.

??? question "For a list of length 6, which node does `middle` return?"
    The fourth node (index 3), the second of the two middle nodes.

??? question "In Reorder List, why must the first half be cut off before weaving?"
    Otherwise, the last node of the first half still points into the second half, and the weave creates a loop.

## Follow-ups interviewers ask

??? question "Can you reverse a linked list recursively? What does it cost?"
    Yes: reverse the rest, then make the next node point back to this one. It is O(n) time, but also O(n) stack depth. So a long list can reach Python's recursion
    limit. The loop version uses O(1) memory.

??? question "Prove that fast and slow pointers meet if there's a cycle."
    When both are in the cycle, the gap between them becomes one smaller at each step (fast gains one node per step). So it reaches zero within one lap.

??? question "Palindrome Linked List without changing the list?"
    The O(1)-memory method reverses the second half, so restore it afterwards by reversing it again. If you may not change it at all, you need O(n) memory, for
    example to copy the values into a list.
<div class="done-box" data-lesson="11.2"></div>
