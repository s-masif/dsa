# 17.1 Binary trees and depth-first traversal

*Core · about 40 minutes · builds on [14.1](../recursion/recursion.md), [10.1](../core/stacks.md), [11.1](../core/linked-lists.md)*

**You already know** linked-list nodes, recursion, and that recursion uses a stack.

**After this lesson you'll be able to** describe a binary tree's parts, build one from LeetCode's list format, and visit
every node in preorder, inorder and postorder, both recursively and with an explicit stack.

## The idea: nodes with two children

A **binary tree** is like a linked list where each node has up to **two** next references, `left` and `right`.

```python
--8<-- "dsa/u17_trees.py:node"
```

```mermaid
flowchart TB
  A["1 (root)"] --> B["2"]
  A --> C["3"]
  B --> D["4 (leaf)"]
  B --> E["5 (leaf)"]
  C --> F["6 (leaf)"]
  C --> G["7 (leaf)"]
```

Vocabulary: the top node is the **root**; nodes without children are **leaves**; a node with its descendants forms a
**subtree**. The **depth** of a node counts edges from the root; the **height** of a tree counts nodes (or edges, so
check each problem's definition) on the longest root-to-leaf path.

Every subtree is itself a binary tree, so most tree code is recursive: handle the node, recurse into `left` and
`right`, and treat `None` as the base case.

### LeetCode's list format

LeetCode writes trees level by level, with `null` for a missing child: `[1, 2, 3, 4, 5, null, 7]`. This builder turns
such a list into nodes (useful for testing your solutions locally):

```python
--8<-- "dsa/u17_trees.py:build"
```

## Depth-first traversal: three orders

Visiting "node, then everything in the left subtree, then everything in the right" goes **deep** before it goes
wide. The three orders differ only in **when the node itself is recorded**:

```python
--8<-- "dsa/u17_trees.py:dfs-recursive"
```

Preorder:

<div class="stepper" data-trace="tree-preorder"></div>

Inorder:

<div class="stepper" data-trace="tree-inorder"></div>

Postorder:

<div class="stepper" data-trace="tree-postorder"></div>

| Order | Node is visited | Typical use |
| --- | --- | --- |
| Preorder | before its subtrees | Copying or serialising a tree; passing information **down** |
| Inorder | between its subtrees | Binary search trees: gives values in sorted order (18.1) |
| Postorder | after its subtrees | Computing something **from the children up** (height, size) |

**Time and memory:** each node is visited once: **O(n) time**. The recursion depth equals the tree height h, so **O(h) space**:
O(log n) for a balanced tree, O(n) for a tree shaped like a chain.

## Without recursion: an explicit stack

Recursion uses the call stack; you can manage a stack yourself instead, which avoids Python's recursion limit on
deep trees.

```python
--8<-- "dsa/u17_trees.py:dfs-iterative"
```

Preorder pushes the right child before the left, so the left is popped first. Inorder walks left as far as possible,
saving the path on the stack, then visits a node and moves to its right subtree. We checked both against the
recursive versions on 500 random trees.

## Common mistakes

- Forgetting the `None` base case: `AttributeError: 'NoneType' object has no attribute 'left'`.
- Confusing height definitions (nodes versus edges): read the problem.
- Recursing on a 10⁵-node chain: use the iterative version.

## Practice

--8<-- "practice-17.1.md"

## Quick check

??? question "For the tree [1, 2, 3, 4, 5, null, 7], write the preorder, inorder and postorder sequences."
    Preorder 1 2 4 5 3 7; inorder 4 2 5 1 3 7; postorder 4 5 2 7 3 1.

??? question "Why is traversal space O(h) and not O(n)?"
    At any moment the stack holds only the nodes on the path from the root to the current node, at most h of them.

<div class="done-box" data-lesson="17.1"></div>
