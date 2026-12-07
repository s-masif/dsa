# 20.1 Tries

*Core · about 30 minutes · builds on [17.1](binary-trees.md), [5.1](../core/hash-maps.md)*

**You already know** trees and hash maps.

**After this lesson you'll be able to** store a set of words so that "is this a word?" and "does any word start with this?" are
quick, however many words you store.

## The problem

You have 100,000 words and must answer many "does any word start with `pre`?" questions. A set answers "is `pre` a
word?" quickly, but not prefix questions; scanning all words for each query is slow.

## The idea: share common prefixes

A **trie** (prefix tree) stores words as paths from the root, one character per edge. Words with a common prefix share
the start of their path. A marker on a node says "a word ends here".

```mermaid
flowchart TB
  R["root"] --> C["c"] --> A["a"] --> T["t ($)"]
  A --> R2["r ($)"]
  R --> D["d"] --> O["o"] --> G["g ($)"]
```

(The words are cat, car, dog.) Here each node is simply a dict from character to child, and the key `"$"` marks the
end of a word:

```python
--8<-- "dsa/u19_heaps.py:trie"
```

**Time and memory:** insert, search and prefix check are **O(L)** for a word or prefix of length L, independent of how many words
are stored. Space is O(total characters inserted) in the worst case, less when prefixes are shared. We compared
it with a set of words and `str.startswith` on 1,000 random queries.

## Where tries help

- **Prefix queries**, autocomplete, "word starts with".
- **Searching many words at once** in a grid (Word Search II): walk the trie and the grid together, so all words
  sharing a prefix are explored once.
- **Wildcard search** such as `b.d`: at a `.`, try every child.

## Common mistakes

- Treating "the path exists" as "the word exists": `search` must check the end marker.
- Forgetting that the end marker `"$"` isn't a real character (choose a key that can't appear in words).

## Practice

--8<-- "practice-20.1.md"

## Quick check

??? question "After inserting 'car' only, what do `search('ca')` and `starts_with('ca')` return?"
    False and True: the path exists, but no word ends at 'a'.

<div class="done-box" data-lesson="20.1"></div>
