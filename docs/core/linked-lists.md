# 11.1 Linked lists

*Core · about 50 minutes · builds on [1.1](../foundations/python-references.md), [4.1](arrays.md)*

An array keeps its items side by side in one block of memory. That makes `a[i]` immediate. It also makes inserting in the middle slow, because everything
after the new item must move along.

A *linked list* makes the opposite trade. Its items can be anywhere in memory, and each item simply holds a reference to the next item. So:

- reaching the hundredth item takes a hundred steps;
- but inserting or removing an item, when you are already standing next to it, means changing one or two references and moving nothing.

In everyday Python, you will rarely build a linked list yourself, because `list` and `deque` are faster in practice. Linked lists matter for two other reasons:

1. **Interviewers like them**, because they test whether you can change references carefully without losing anything.
2. **They are the simplest structure made of *nodes* joined by references.** Trees and graphs are exactly that. Getting comfortable here makes Parts IV and V much easier.

## Nodes and next references

A *node* holds a value and a reference to the next node. A list is just a reference to its first node, called the *head*. The last node's `next` is `None`, which marks the
end.

```mermaid
flowchart LR
  H["head"] --> A["3"] --> B["7"] --> C["1"] --> N["None"]
```

```python
--8<-- "dsa/u11_linked_lists.py:node"
```

`from_list` and `to_list` change a Python list into a linked list and back. They make testing easy.

Walking a linked list is always the same loop: `while node: … ; node = node.next`. There is no `len` and no indexing. To reach the k-th node, you follow k references.

**Comparing the costs with an array makes the trade clear:**

| Operation | Array | Linked list |
| --- | --- | --- |
| reach the k-th item | O(1) | O(k) |
| insert or delete at the front | O(n): everything shifts | O(1) |
| insert or delete *after a node that you already hold* | O(n) | O(1) |
| find a value | O(n) | O(n) |

## Changing links without losing anything

Almost every linked-list bug comes from changing a reference too early and losing the rest of the list. Learn two small operations exactly.

**Delete the node after `prev`.** Make `prev` skip over it: `prev.next = prev.next.next`. Nothing can reach the skipped node any more, and Python reclaims its memory.

**Insert a new node `new` after `prev`.** Do it in this order:

1. First, point `new` at the rest of the list: `new.next = prev.next`.
2. Then, point `prev` at `new`: `prev.next = new`.

If you do it in the other order, `prev.next` already points at `new` when you read it. So `new` ends up pointing at itself, and the rest of the list is lost.

When in doubt, draw three boxes and arrows on paper, and change one arrow at a time.

### The dummy node

Deleting the head is awkward, because there is no node before it whose `next` you can change. You can handle it as a special case. But there is a cleaner way: put a
*dummy* node (also called a *sentinel*) in front of the head.

- Now every real node, including the head, has a node before it.
- So the special case disappears.
- The real list starts at `dummy.next`, which is what you return at the end.

```python
--8<-- "dsa/u11_linked_lists.py:delete-value"
```

**After unlinking a node, `prev` does *not* move forward.** The node that just became `prev.next` has not been checked yet, and it might also need deleting. Moving `prev`
anyway is the most common bug in this function: it lets the second of two neighbouring targets survive.

## The kinds of linked-list problems

### Walking and measuring

Finding the length, the k-th node, the last node, or whether a value is present are all single walks. The only care needed: check `node` (or `node.next`) for `None` before
you follow it.

### Deleting and inserting

Examples: removing all nodes with some value, removing duplicates, inserting into a sorted list. Ask two questions:

1. Can the head change? If yes, use a dummy node.
2. After a change, which node should I look at next?

### Rewiring

Examples: reversing a list, reversing part of it, swapping pairs, rotating. These change many references. The technique is to keep a small number of named references
(`prev`, `node`, `nxt`) and update them in a fixed order. Reversal is the core example, and it opens lesson 11.2.

### Two-pointer tricks

Finding the middle, detecting a cycle, finding the n-th node from the end, and finding where two lists meet all use two references. The references move at different
speeds, or with a fixed gap between them. Those are also in lesson 11.2.

### Designing a list

Some problems ask you to build the list class yourself, with methods like "insert at index" and "delete at index". These are the best practice there is for handling
references. Every method has edge cases at the head, at the tail, and at positions that do not exist. Design Linked List below is one.

## Spotting it in a problem

Linked-list problems usually say so: "given the head of a linked list". The useful question is what kind of work the problem asks for:

- **If the head might change,** use a dummy node.
- **If you need to look back,** remember that a singly linked list cannot go backwards. Keep a `prev` reference as you walk.

Before you write any pointer code, draw three nodes on paper and trace the changes by hand. It takes a minute and saves many.

## Worked problems

### LeetCode 203 · Remove Linked List Elements (Easy)

Given the head of a linked list and a value `val`, remove every node whose value is `val`, and return the new head. For `[1,2,6,3,4,5,6]` with `val = 6`, the result is
`[1,2,3,4,5]`.

This is the `delete_all` function above. Two things need explaining:

1. **The dummy node.** It exists because the head itself might hold `val`. So might the new head after it, as in `[7,7,7]` with `val = 7`.
2. **`prev` stays where it is after a deletion**, as explained above.

**Cost.** The walk visits each node once, so the time is O(n). Apart from the dummy node, the extra memory is O(1).

The tests compare it with filtering a normal Python list.

### LeetCode 83 · Remove Duplicates from Sorted List (Easy)

Given the head of a *sorted* linked list, delete duplicates so that each value appears once, and return the list. For `[1,1,2,3,3]`, the result is `[1,2,3]`.

**The idea.** The list is sorted, so every copy of a value is right next to the others. Stand on a node, and look at the next one:

- **Same value:** skip it by linking past it. Stay where you are, because the node that now follows might be another copy.
- **Different value:** move on.

The first node of each run is always kept. So the head never changes, and no dummy node is needed.

```python
--8<-- "dsa/worked/l11_1.py:lc83"
```

**The loop condition `node and node.next`** checks both references before the body reads `node.next.val`. That avoids an error on the last node, and on an empty list.

**Cost.** One pass: O(n) time and O(1) extra memory.

This is the linked-list version of the read-and-write dedupe in lesson 6.2. In an array, we had to copy the kept values forward. In a linked list, we just skip the nodes
that we do not want.

### LeetCode 707 · Design Linked List (Medium)

Implement a class `MyLinkedList` with `get(index)`, `addAtHead(val)`, `addAtTail(val)`, `addAtIndex(index, val)` and `deleteAtIndex(index)`. The rules:

- Positions start at 0.
- An invalid index makes `get` return −1, and makes the other methods do nothing.
- `addAtIndex` with an index equal to the length appends at the end.

**The cleanest design uses two ideas from this lesson:**

1. **A dummy node** before position 0, so that every insertion and deletion has a node before it, including at the head.
2. **One helper, `_before(index)`,** which walks from the dummy to the node just before a position.

With that helper, every method is a couple of lines: check the index, find the node before, change one or two references, update the size.

```python
--8<-- "dsa/worked/l11_1.py:lc707"
```

**Keeping a `size` counter** makes the index checks O(1). Without it, you would have to walk the list to find out whether an index exists.

**Note the two different checks** for a valid index. Mixing them up is the most common bug here:

| Methods | Valid index |
| --- | --- |
| `get`, `deleteAtIndex` | `index < size` |
| `addAtIndex` | `index <= size` (equal to the size means "add at the end") |

`addAtHead` and `addAtTail` are just `addAtIndex` with 0 and with the size.

**Cost.** Each operation walks at most `index` steps, so it costs O(index), which is O(n) in the worst case. Keeping a reference to the tail, or making the list *doubly
linked* (each node also points to the node before it), would make `addAtTail` O(1).

(Our methods use Python's snake_case names, such as `add_at_head`.) The tests run the example from the problem. They also compare the class with a normal Python list on
random series of all five operations, including invalid indexes.

## Mistakes people make

1. **Overwriting `node.next` before saving it.** That loses the rest of the list.
2. **Reading `node.next.val` without checking that `node.next` exists.** At the end of the list, that raises an `AttributeError`.
3. **Moving `prev` forward after a deletion.** That skips a node.
4. **Returning the original `head` after the head was deleted.** That returns a removed node. Return `dummy.next` instead.
5. **In design problems, using the wrong bound for valid indexes** (`<` versus `<=`). That breaks either appending or deleting at the end.

## Practice

--8<-- "practice-11.1.md"

## Check yourself

??? question "Why is inserting after a known node O(1) in a linked list but O(n) in an array?"
    The list changes two references, and nothing moves. The array must shift every later item one slot.

??? question "What goes wrong if you write `prev.next = new` before `new.next = prev.next`?"
    `prev.next` already points to `new`. So `new.next = prev.next` makes `new` point to itself, and the rest of the list is lost.

??? question "Why does Remove Duplicates from Sorted List not need a dummy node?"
    The first node of each run of equal values is kept, so the head is never removed.

## Follow-ups interviewers ask

??? question "When would you choose a linked list over a Python list?"
    When you often insert or remove in the middle, and you already hold a reference to the place. That is O(1) for a linked list and O(n) for an array. For most other
    uses, a Python list is faster, because its items are next to each other in memory.

??? question "How do you delete a node when you're given only that node, not the head?"
    Copy the next node's value into it, and unlink the next node. It does not work for the last node. That is worth saying.

??? question "Why use a dummy node?"
    So that the head is not special. Removing or inserting at the front becomes the same code as anywhere else, and the answer is `dummy.next`.
<div class="done-box" data-lesson="11.1"></div>
