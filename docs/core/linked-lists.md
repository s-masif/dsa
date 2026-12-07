# 11.1 Linked lists

*Core · about 30 minutes · builds on [1.1](../foundations/python-references.md), [4.1](arrays.md)*

**You already know** that a Python variable is a reference to an object, and that inserting into the middle of an
array shifts every later item.

**After this lesson you'll be able to** build, walk and modify a singly linked list, and use a dummy node to remove
special cases at the head.

## The problem

Arrays keep items in one block, which makes inserting or deleting in the middle O(n). What if each item simply
**pointed to the next one**, wherever it's in memory? Then inserting means changing a couple of references.

## The idea: nodes and next references

A **node** holds a value and a reference to the following node. The list is just a reference to the first node, the
**head**. The last node's `next` is `None`.

```mermaid
flowchart LR
  H["head"] --> A["3"] --> B["7"] --> C["1"] --> N["None"]
```

```python
--8<-- "dsa/u11_linked_lists.py:node"
```

Walking a list is always the same loop: `while node: ...; node = node.next`. There's no `len` and no indexing:
reaching the k-th node takes k steps.

| Operation | Array (list) | Singly linked list |
| --- | --- | --- |
| Access the k-th item | O(1) | O(k) |
| Insert/delete at the front | O(n) | O(1) |
| Insert/delete after a node you already hold | O(n) | O(1) |
| Find a value | O(n) | O(n) |

In Python, linked lists rarely beat `list` or `deque` in practice. They matter because interviewers use them to test
**careful pointer manipulation**, and because they're the building block of trees and graphs.

## Changing links

To delete the node after `prev`, make `prev` skip it: `prev.next = prev.next.next`. To insert `new` after `prev`:
`new.next = prev.next`, **then** `prev.next = new` (the other order loses the rest of the list).

### The dummy node

Deleting the **head** is a special case: there's no node before it. A **dummy** (sentinel) node placed before the
head removes that case; the real list starts at `dummy.next`.

```python
--8<-- "dsa/u11_linked_lists.py:delete-value"
```

Notice that after unlinking, `prev` does **not** move: the new `prev.next` hasn't been checked yet.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Overwriting `node.next` before saving it | The rest of the list is lost |
| Accessing `node.next.val` without checking `node.next` | `AttributeError` on `None` |
| Advancing `prev` after deleting | Skips a node; consecutive targets survive |
| Returning `head` after the head was deleted | Return `dummy.next` |

## When to reach for it

Linked lists are usually given by the problem ("given the head of a linked list"). Reach for a **dummy node**
whenever the head might change, and draw three nodes on paper before writing pointer code.

## Practice

--8<-- "practice-11.1.md"

## Quick check

??? question "Why is inserting after a known node O(1) in a linked list but O(n) in an array?"
    The list changes two references; nothing moves. The array must shift every later item one slot.

??? question "What goes wrong if you write `prev.next = new` before `new.next = prev.next`?"
    `prev.next` now points to `new`, so `new.next = prev.next` makes `new` point to itself and the rest of the list
    is lost.

<div class="done-box" data-lesson="11.1"></div>
