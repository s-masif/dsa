# 11.2 Linked-list techniques

*Core · about 75 minutes · builds on [6.2](two-pointers-same-direction.md), [11.1](linked-lists.md)*

Most linked-list interview problems are built from a small set of moves: reverse a list, merge two sorted lists, find
the middle, detect a loop, and keep two references a fixed distance apart. Each move is only a few lines long, but each
one has a detail that's easy to get wrong, and the harder problems simply combine two or three of them. So this lesson
treats the moves one at a time, explains why each one works, and then shows how they snap together in the worked
problems.

Everything here runs in one or two passes and uses O(1) extra memory. That's the point of these techniques: with an
array you could copy everything into a list and solve the problem there, but interviewers usually ask you not to, and
these moves are how you avoid it.

## Reversal: turn every arrow around

To reverse a list, walk it once and point each node back at the one before it. The difficulty is that as soon as you
change `current.next`, you lose your way to the rest of the list. So you need three references: `prev`, the head of the
part already reversed; `current`, the node being turned around; and `following`, saved *before* `current.next` is
overwritten.

<div class="stepper" data-trace="reverse-list"></div>

```python
--8<-- "dsa/u11_linked_lists.py:reverse"
```

The loop keeps one promise: `prev` is the head of the reversed version of the nodes visited so far, and `current` is the
head of the part not yet visited. When `current` becomes `None`, everything has been visited, so `prev` is the head of the
whole reversed list. That's O(n) time and O(1) extra memory. If you remember only one linked-list routine, make it this
one, because it appears inside half the problems that follow.

## Merging two sorted lists

Merging is the same-direction two-pointer idea from lesson 6.2, with one reference into each list. Repeatedly compare the
two front nodes, attach the smaller one to the end of the result, and move along in the list it came from.

```python
--8<-- "dsa/u11_linked_lists.py:merge"
```

The dummy node avoids a special case for the very first node of the result. When one list runs out, the rest of the
other is already sorted, so it can be attached in a single step. Using `<=` rather than `<` takes equal values from the
first list first, which keeps the merge *stable*, a property that matters in merge sort (lesson 15.1). The time is
O(n + m), and no new nodes are created.

## Fast and slow pointers

Move one reference, `slow`, one step at a time, and another, `fast`, two steps at a time. Several useful facts fall out.

### Finding the middle

When `fast` reaches the end, `slow` has gone half as far, so it's standing at the middle.

```python
--8<-- "dsa/u11_linked_lists.py:middle"
```

For a list of even length there are two middle nodes, and this version returns the second one. If a problem needs the
first one instead (as when splitting a list into two halves where the first half may keep the extra node), start `fast`
one step ahead, at `head.next`. Decide which one you need *before* writing the loop, and check with lists of length 1,
2, 3 and 4 by hand.

### Detecting a cycle

If the list loops back on itself, `fast` never reaches `None`; the two references just go round and round. Do they
meet? Yes. Once both are inside the loop, measure the distance from `slow` forward to `fast` along the loop. Each step,
`fast` moves two and `slow` moves one, so the distance shrinks by exactly one. It can't jump over zero, so within one
lap it reaches zero, and they meet.

```python
--8<-- "dsa/u11_linked_lists.py:has-cycle"
```

### Where does the cycle start?

This one needs a little algebra, and it's worth doing once properly. Let a be the number of steps from the head to the
first node of the cycle, c the length of the cycle, and suppose the two references meet b steps into the cycle. At that
moment `slow` has walked a + b steps and `fast` has walked twice as many. The extra a + b steps that `fast` walked were
spent going round the loop, so a + b is a whole number of laps, a multiple of c.

Now here's the trick. From the meeting point, which is b steps into the cycle, walking a more steps takes you to
b + a steps into the cycle, which is a whole number of laps, which is the cycle's first node. And walking a steps from
the head also takes you to the cycle's first node, by the definition of a. So put one reference back at the head, leave
the other at the meeting point, and move both one step at a time. They meet exactly at the start of the cycle.

```python
--8<-- "dsa/u11_linked_lists.py:cycle-start"
```

The tests check every possible cycle position for lists of up to 11 nodes.

The same idea solves a puzzle that has nothing to do with linked lists on the surface. Given n + 1 numbers from 1 to n,
with exactly one value repeated, find it without changing the list and with O(1) extra memory. Treat each value as a
"next" reference, `i → nums[i]`. Two different positions point to the repeated value, so following the references from
position 0 enters a loop exactly at the repeated value. Finding the start of that loop finds the duplicate.

```python
--8<-- "dsa/u06_two_pointers.py:has-cycle-array"
```

## A fixed gap: the n-th node from the end

To remove the n-th node from the end in one pass, open a gap. Start two references, `lead` and `trail`, at a dummy node
before the head, move `lead` n + 1 steps ahead, then move both together until `lead` falls off the end. Since the gap
stays fixed, `trail` is then exactly one node *before* the one to remove, which is where you need to be to unlink it.

```python
--8<-- "dsa/u11_linked_lists.py:remove-nth"
```

The gap of n + 1 rather than n is the detail to get right: with n, `trail` lands *on* the node instead of before it.
The dummy node handles the case where the node to remove is the head itself.

## The kinds of linked-list problems

With the moves in hand, most problems sort into a few groups. Reversal problems reverse all or part of a list, or reverse
in groups. Merging problems combine sorted lists, two at a time or many at once (with a heap, lesson 19.2). Speed
problems use fast and slow references to find the middle, a loop, or the start of a loop. Gap problems use a fixed
distance between two references to find positions measured from the end. And *combination* problems chain several moves:
find the middle, reverse the second half, then compare or weave the two halves. The worked problems below are all
combinations, because that's where the real interview difficulty is.

## Spotting it in a problem

"**Reverse**" a list or part of it points to reversal. "**Cycle**", "**loop**", "**middle**", "**k-th from the end**"
point to fast-and-slow or fixed-gap references. "**Merge** sorted lists" points to the attach-the-smaller-front loop. And
any problem that wants to compare or combine the **first half and the second half** of a list, especially "**palindrome**"
or "**reorder**", is almost certainly middle-plus-reverse.

## Worked problems

### LeetCode 234 · Palindrome Linked List (Easy)

Given the head of a linked list, decide whether its values read the same forwards and backwards. The follow-up asks for
O(n) time and O(1) extra memory.

The easy answer copies the values into a Python list and compares it with its reverse. That's O(n) time but O(n) memory.
To meet the follow-up, combine two moves. Find the middle with fast and slow references, reverse the second half in
place, and then walk the first half and the reversed second half together, comparing values. If every pair matches, the
list is a palindrome.

```python
--8<-- "dsa/worked/l11_2.py:lc234"
```

When the length is odd, `slow` stops on the exact middle node and the reversed half starts there, so the middle node
ends up at the end of the reversed half and is finally compared with itself, which always matches. When the length is
even, the two halves have the same length. The comparison stops when the reversed half runs out, and the tests confirm
both cases on random lists of 1s and 2s, which produce plenty of palindromes. The time is O(n) and the extra memory O(1).

One honest remark: this solution changes the list. Good practice, and something an interviewer may ask about, is to
reverse the second half back afterwards, so the caller gets their list back as it was.

### LeetCode 143 · Reorder List (Medium)

Given a list L0 → L1 → … → Ln, reorder it in place to L0 → Ln → L1 → Ln−1 → L2 → …. For `[1,2,3,4,5]` the result is
`[1,5,2,4,3]`. You must change the links, not just the values.

Look at the target order. It takes one node from the front, one from the back, one from the front, and so on. Taking
from the back of a singly linked list is impossible directly, but if the second half were reversed, "taking from the
back" would become "taking from the front of the reversed half". So the solution is three moves in a row. Cut the list
after its first half. Reverse the second half. Then weave the two lists together, one node from each in turn.

```python
--8<-- "dsa/worked/l11_2.py:lc143"
```

The middle-finding loop here starts `fast` at `head.next`, so that for an odd length the first half keeps the middle node,
which is what the target order needs: in `[1,2,3,4,5]` the halves are `[1,2,3]` and `[5,4]`. Cutting with
`slow.next = None` matters, otherwise the first half would still run into the second and the weave would create a loop.
In the weaving loop, both "next" references are saved before any link changes, the same discipline as in reversal. Each
step is O(n), so the total is O(n) time and O(1) extra memory. The tests compare the result with the target order computed
from a plain Python list.

### LeetCode 19 · Remove Nth Node From End of List (Medium)

Given the head of a list and a number n, remove the n-th node from the end and return the head. The follow-up asks for a
single pass.

The two-pass answer counts the length L first and then removes the (L − n)-th node from the front, which is fine and
worth mentioning. The one-pass answer is the fixed-gap code shown earlier in this lesson. What makes it a Medium is the
edge cases, so walk through them out loud. If n equals the length, the node to remove is the head; the dummy node makes
that an ordinary unlink, because `trail` stays at the dummy. If the list has one node and n is 1, the result is an empty
list, `dummy.next` is `None`, and that's what we return. The time is O(L) with O(1) extra memory. The tests compare the
function with deleting from a Python list, over every valid n for random lists.

### LeetCode 202 · Happy Number (Easy)

Replace a number by the sum of the squares of its digits, and repeat. If you reach 1, the number is happy; otherwise the sequence goes round a cycle forever. Is n happy?

There's no linked list in sight, but there is one in disguise: each number points to exactly one "next" number. Either the chain reaches 1 (which points to itself)
or it enters a cycle, which is exactly the situation fast and slow pointers handle. A set of seen numbers works too and is just as good an answer; the pointer
version uses O(1) memory.

```python
--8<-- "dsa/worked/l11_2.py:lc202"
```

Why can't the sequence grow forever? A number with d digits has a digit-square sum of at most 81d, which is smaller than the number itself once it has four or more
digits, so the values soon fall below 1,000 and stay there. The tests compare it with the set version for random n up to a million.

### LeetCode 138 · Copy List with Random Pointer (Medium)

Each node has a `next` pointer and a `random` pointer that can point to any node in the list or to `None`. Return a deep copy: new nodes, with the same shape of
pointers among the copies.

The straightforward answer uses a dictionary from each old node to its copy: one pass to make the copies, a second to set `next` and `random` through the dictionary.
That's O(n) memory and perfectly fine. The answer below avoids the dictionary by interleaving: put each copy right after its original, A → A′ → B → B′. Then the copy of
`node.random` is simply `node.random.next`, and a last pass separates the two lists, restoring the original.

```python
--8<-- "dsa/worked/l11_2.py:lc138"
```

O(n) time and O(1) extra memory beyond the copies. LeetCode writes the lists as [value, random index] pairs; the tests build lists from those pairs, run the copy, and check
that the copy has the same shape, that every copied node is new, and that the original list is unchanged afterwards. They replay the statement's examples and random lists.

### LeetCode 25 · Reverse Nodes in k-Group (Hard)

Reverse the list k nodes at a time. If fewer than k nodes are left at the end, leave them as they are. Change the links, not the values.

This is the reversal from the start of the lesson, applied to one group at a time, with careful reconnection. Keep `before`, the node just before the next group
(a dummy at first). Check that k nodes exist; if not, stop. Reverse the group so that its first node points to whatever came after the group; then the old last node
is the group's new front, `before.next` should point to it, and the old first node (now the group's tail) becomes the next `before`.

```python
--8<-- "dsa/worked/l11_2.py:lc25"
```

Each node is visited twice (once to check the group exists, once to reverse it): O(n) time and O(1) memory. The tests compare it with reversing slices of a Python list.

## Mistakes people make

Writing `while fast.next and fast:` crashes when `fast` is `None`; check `fast` first. Forgetting to save `current.next`
during reversal loses the rest of the list. Using a gap of n instead of n + 1 when removing from the end puts `trail` on
the node instead of before it. Not cutting the first half off before weaving creates a loop. And mixing up which middle
node your loop returns for even lengths breaks the problems that split a list into halves.

## Practice

--8<-- "practice-11.2.md"

## Check yourself

??? question "Why must the fast and slow references meet if there's a cycle?"
    Once both are in the cycle, the distance from slow forward to fast shrinks by exactly one each step, so it reaches
    zero within one lap.

??? question "For a list of length 6, which node does `middle` return?"
    The fourth node (index 3), the second of the two middle nodes.

??? question "In Reorder List, why must the first half be cut off before weaving?"
    Otherwise the last node of the first half still points into the second half, and the weave creates a loop.

## Follow-ups interviewers ask

??? question "Can you reverse a linked list recursively? What does it cost?"
    Yes: reverse the rest, then make the next node point back to this one. It's O(n) time but also O(n) stack depth, so a long list can hit Python's
    recursion limit; the loop version uses O(1) memory.

??? question "Prove that fast and slow pointers meet if there's a cycle."
    Once both are in the cycle, the gap between them shrinks by one each step (fast gains one node per step), so it reaches zero within one lap.

??? question "Palindrome Linked List without changing the list?"
    The O(1)-memory method reverses the second half, so restore it afterwards by reversing it again. Without changing it at all, you need O(n) memory,
    such as copying the values into a list.
<div class="done-box" data-lesson="11.2"></div>
