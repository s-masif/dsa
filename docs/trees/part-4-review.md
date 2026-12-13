# Part IV review

*Core · several sessions · builds on Parts II to IV*

This review mixes tree and heap problems. It does not say which shape or pattern each one needs. Work as in the [Part II review](../core/part-2-review.md):

1. the routine first;
2. then the technique, and the reason why it fits;
3. only then the hint.

## From clues to techniques

| If the problem says or implies… | First try | Lesson |
| --- | --- | --- |
| visit every node; copy / serialise a tree | DFS (pre-, in-, postorder) | [17.1](binary-trees.md) |
| level by level, nearest to the root, right side view | BFS with a queue | [17.2](breadth-first.md) |
| answer at a node from its children | Return a value up | [17.3](tree-recursion.md) |
| depends on the path from the root | Pass information down | [17.3](tree-recursion.md) |
| longest / largest path anywhere in the tree | Return one value, record another | [17.3](tree-recursion.md) |
| BST: sorted order, k-th smallest, ranges | Inorder, or search left/right | [18.1](binary-search-trees.md) |
| k largest / smallest / closest; merge k sorted | Heap of size k | [19.2](heap-patterns.md) |
| median of a stream, balance two halves | Two heaps | [19.2](heap-patterns.md) |
| prefixes, many words at once | Trie | [20.1](tries.md) |

### Questions that separate look-alikes

- *Heap, or sort?*
    - Do items keep arriving, or do you need only k of them? Use a heap.
    - Is everything known at the start, and is the full order needed? Sort.
- *DFS, or BFS on a tree?* For anything about levels or the shallowest node, use BFS. Otherwise, DFS is shorter to write.

## Mixed practice

--8<-- "practice-IV.R.md"

<div class="done-box" data-lesson="IV.R"></div>
