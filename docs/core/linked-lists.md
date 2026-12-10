# 11.1 Linked lists

*Core · about 50 minutes · builds on [1.1](../foundations/python-references.md), [4.1](arrays.md)*

An array keeps its items side by side in one block of memory. That's what makes `a[i]` instant, and it's also what
makes inserting in the middle slow: everything after the new item has to shuffle along. A linked list makes the
opposite trade. Its items can live anywhere in memory, and each one simply holds a reference to the next. Reaching the
hundredth item now takes a hundred steps, but inserting or removing an item, once you're standing next to it, means
changing one or two references and moving nothing.

In everyday Python you'll rarely build a linked list yourself, because `list` and `deque` are faster in practice. They
matter for two other reasons. Interviewers love them, because they test whether you can change references carefully
without losing anything. And they're the simplest example of a structure made of *nodes* joined by references, which is
exactly what trees and graphs are. Getting comfortable here makes Parts IV and V much easier.

## Nodes and next references

A *node* holds a value and a reference to the following node. A list is just a reference to its first node, called the
*head*. The last node's `next` is `None`, which marks the end.

```mermaid
flowchart LR
  H["head"] --> A["3"] --> B["7"] --> C["1"] --> N["None"]
```

```python
--8<-- "dsa/u11_linked_lists.py:node"
```

`from_list` and `to_list` convert between a Python list and a linked list, which makes testing easy. Walking a linked
list is always the same loop: `while node: … ; node = node.next`. There's no `len` and no indexing. To reach the k-th
node, you follow k references.

Comparing the costs with an array makes the trade clear. Reaching the k-th item is O(1) in an array and O(k) in a linked
list. Inserting or deleting at the front is O(n) in an array, because everything shifts, and O(1) in a linked list.
Inserting or deleting *after a node you're already holding* is O(n) in an array and O(1) in a linked list. Finding a value
is O(n) in both.

## Changing links without losing anything

Almost every linked-list bug comes from changing a reference too early and losing the rest of the list. Two small
operations are worth learning exactly.

To delete the node after `prev`, make `prev` skip over it: `prev.next = prev.next.next`. The skipped node is no longer
reachable, and Python will reclaim it.

To insert a new node `new` after `prev`, first point `new` at the rest of the list, `new.next = prev.next`, and *then*
point `prev` at `new`, `prev.next = new`. Do it in the other order and `prev.next` already points at `new` when you read
it, so `new` ends up pointing at itself and the rest of the list is gone. When in doubt, draw three boxes and arrows on
paper and change one arrow at a time.

### The dummy node

Deleting the head is awkward, because there's no node before it whose `next` you can change. You can handle it as a
special case, but there's a cleaner way: put a *dummy* node (also called a sentinel) in front of the head. Now every real
node, including the head, has a node before it, and the special case disappears. The real list starts at `dummy.next`,
which is what you return at the end.

```python
--8<-- "dsa/u11_linked_lists.py:delete-value"
```

Notice that after unlinking a node, `prev` does *not* move forward. The node that has just become `prev.next` hasn't been
checked yet, and it might also need deleting. Moving `prev` anyway is the most common bug in this function: it lets the
second of two neighbouring targets survive.

## The kinds of linked-list problems

### Walking and measuring

Finding the length, the k-th node, the last node, or whether a value is present are all single walks. The only care
needed is checking `node` (or `node.next`) for `None` before following it.

### Deleting and inserting

Removing all nodes with some value, removing duplicates, inserting into a sorted list. The questions to ask are: can
the head change? If yes, use a dummy node. And after a change, which node should I look at next?

### Rewiring

Reversing a list, reversing part of it, swapping pairs, rotating. These change many references, and the technique is to
keep a small number of named references (`prev`, `node`, `nxt`) and update them in a fixed order. Reversal is the core
example and opens lesson 11.2.

### Two-pointer tricks

Finding the middle, detecting a cycle, finding the n-th node from the end, and finding where two lists meet all use two
references that move at different speeds or with a fixed gap. Those are also in lesson 11.2.

### Designing a list

Some problems ask you to build the list class yourself, with methods like "insert at index" and "delete at index". These
are the best practice there is for reference handling, because every method has edge cases at the head, at the tail, and
at positions that don't exist. Design Linked List below is one.

## Spotting it in a problem

Linked-list problems usually say so: "given the head of a linked list". The useful question is what kind of work is
being asked for. If the head might change, reach for a dummy node. If you need to look back, remember that a singly linked
list can't go backwards, so you'll need to keep a `prev` reference as you walk. And before writing any pointer code, draw
three nodes on paper and trace the changes by hand. It takes a minute and saves many.

## Worked problems

### LeetCode 203 · Remove Linked List Elements (Easy)

Given the head of a linked list and a value `val`, remove every node whose value is `val`, and return the new head. For
`[1,2,6,3,4,5,6]` with `val = 6` the result is `[1,2,3,4,5]`.

This is the `delete_all` function above. The two things to explain are the dummy node, which exists because the head
itself might hold `val` (and so might the new head after it, as in `[7,7,7]` with `val = 7`), and the fact that `prev` stays
put after a deletion. The walk visits each node once, so the time is O(n), and apart from the dummy node the extra memory
is O(1). The tests compare it with filtering an ordinary Python list.

### LeetCode 83 · Remove Duplicates from Sorted List (Easy)

Given the head of a *sorted* linked list, delete duplicates so that each value appears once, and return the list. For
`[1,1,2,3,3]` the result is `[1,2,3]`.

Because the list is sorted, every copy of a value sits right next to the others. So stand on a node and look at the next
one. If it has the same value, skip it by linking past it, and stay where you are, because the node that now follows
might be another copy. If it's different, move on. The first node of each run is always kept, so the head never changes
and no dummy node is needed.

```python
--8<-- "dsa/worked/l11_1.py:lc83"
```

The loop condition `node and node.next` checks both references before the body reads `node.next.val`, which avoids an
error on the last node and on an empty list. One pass, O(n) time, O(1) extra memory. This is the linked-list version of
the read-and-write dedupe in lesson 6.2. In an array we had to copy kept values forward; in a linked list we just skip the
unwanted nodes.

### LeetCode 707 · Design Linked List (Medium)

Implement a class `MyLinkedList` with `get(index)`, `addAtHead(val)`, `addAtTail(val)`, `addAtIndex(index, val)` and
`deleteAtIndex(index)`. Positions start at 0. An invalid index makes `get` return −1 and makes the other methods do
nothing. `addAtIndex` with an index equal to the length appends at the end.

The cleanest design uses two ideas from this lesson. A dummy node sits before position 0, so that every insertion and
deletion has a node before it, including at the head. And a single helper, `_before(index)`, walks from the dummy to the
node just before a position. With that helper, every method is a couple of lines: check the index, find the node before,
change one or two references, update the size.

```python
--8<-- "dsa/worked/l11_1.py:lc707"
```

Keeping a `size` counter makes the index checks O(1). Without it, you'd have to walk the list to find out whether an
index exists. Note the two different checks: an index for `get` and `deleteAtIndex` must be less than the size, but an
index for `addAtIndex` may *equal* the size, which means "add at the end". Mixing those up is the most common bug here.
`addAtHead` and `addAtTail` are just `addAtIndex` with 0 and with the size. Each operation walks at most `index` steps, so
the cost is O(index), and O(n) in the worst case; keeping a reference to the tail, or making the list doubly linked, would
make `addAtTail` O(1). (Our methods use Python's snake_case names, such as `add_at_head`.) The tests replay the example from
the problem and compare the class with an ordinary Python list on random sequences of all five operations, including
invalid indexes.

## Mistakes people make

Overwriting `node.next` before saving it loses the rest of the list. Reading `node.next.val` without checking that
`node.next` exists raises an `AttributeError` at the end of the list. Moving `prev` forward after a deletion skips a node.
Returning the original `head` after the head was deleted returns a removed node; return `dummy.next` instead. And in
design problems, using the wrong bound for valid indexes (`<` versus `<=`) breaks either appending or deleting at the end.

## Practice

--8<-- "practice-11.1.md"

## Check yourself

??? question "Why is inserting after a known node O(1) in a linked list but O(n) in an array?"
    The list changes two references and nothing moves. The array has to shift every later item one slot.

??? question "What goes wrong if you write `prev.next = new` before `new.next = prev.next`?"
    `prev.next` already points to `new`, so `new.next = prev.next` makes `new` point to itself, and the rest of the
    list is lost.

??? question "Why does Remove Duplicates from Sorted List not need a dummy node?"
    The first node of each run of equal values is kept, so the head is never removed.

## Follow-ups interviewers ask

??? question "When would you choose a linked list over a Python list?"
    When you insert or remove in the middle often and already hold a reference to the spot, since that's O(1) for a linked list and O(n) for an array. For
    most other uses, a Python list is faster because its items sit next to each other in memory.

??? question "How do you delete a node when you're given only that node, not the head?"
    Copy the next node's value into it and unlink the next node. It doesn't work for the last node, which is worth saying.

??? question "Why use a dummy node?"
    So the head isn't special. Removing or inserting at the front becomes the same code as anywhere else, and the answer is dummy.next.
<div class="done-box" data-lesson="11.1"></div>
