# 20.1 Tries

*Core · about 60 minutes · builds on [5.1](../core/hash-maps.md), [16.2](../recursion/backtracking-permutations.md), [17.1](binary-trees.md)*

A set of words answers "is this exactly a word?" immediately. But many questions about words are about *beginnings*:

- Does any word start with `pre`?
- What are the first three products that begin with what the user has typed so far?
- Which words from a dictionary can be traced through a grid of letters, where every path that you explore is a prefix of something?

For these questions, a plain set is little help. To answer "does any word start with `pre`?", you would have to check every word.

A *trie* (usually pronounced "try", from re*trie*val) stores words in a way that makes prefixes the natural unit. Words that begin in the same way share the same path
from the root. So following a prefix is a walk of a few steps, however many words are stored. It is the structure behind autocomplete, spell checkers and many
word-search puzzles.

## The idea: share common prefixes

A trie stores each word as a path from the root, one character for each step. Words with a common beginning share the start of their path.

A word can end in the middle of another word (`car` inside `cart`). So each node also needs a marker that says "a word ends here".

```mermaid
flowchart TB
  R["root"] --> C["c"] --> A["a"] --> T["t ($)"]
  A --> R2["r ($)"]
  R --> D["d"] --> O["o"] --> G["g ($)"]
```

These are the words cat, car and dog. In Python, the simplest way to build a node is a dictionary from character to child node, with a special key, here `"$"`, that marks the end
of a word.

```python
--8<-- "dsa/u19_heaps.py:trie"
```

What each operation does:

- **Insert** walks down the word, makes missing nodes along the way, and marks the last one.
- **Search** walks down the word, and then checks the marker. That is because a path can exist without a word ending there: after inserting only `car`, the path `c → a` exists,
  but `ca` is not a word.
- **A prefix check** walks down the prefix, and does not care about the marker.

**Cost.** Each operation is **O(L)** for a word or prefix of length L, *however many words are stored*. That is the trie's main advantage. The memory is at most the total number of
characters inserted, and less when words share prefixes.

The tests compare this class with a set of words and `str.startswith`, on 1,000 random queries.

## The kinds of trie problems

**Prefix questions.** "Does any word start with p?", "how many words start with p?", autocomplete. Store extra information in each node, such as a count, or the first few words that
pass through it. Then a prefix query becomes a walk plus a lookup. Search Suggestions System, below, stores the first three words at each node.

**Wildcard search.** Patterns like `b.d`, where `.` matches any letter. At a normal letter, follow one child. At a `.`, try every child. That is backtracking (lesson 16.1) over the
trie. Add and Search Words, below, is this kind.

**Searching for many words at once.** When you need to find many words in the same text or grid, put all of them in one trie, and walk the trie and the text together.

- Every prefix that several words share is explored only once.
- Paths that do not begin any word are stopped immediately.

Word Search II, below, is the classic. It is one of the problems where a trie changes an impossibly slow solution into a fast one.

**Bitwise tries.** A trie over the binary digits of numbers, one bit for each level. It answers questions like "which number in this set gives the largest XOR with x?": walk down, and
prefer the opposite bit at each step. It is a specialised method, but the same idea.

## Spotting it in a problem

**The words are:** "**prefix**", "**starts with**", "**autocomplete**", "**suggestions**", "**dictionary of words**" together with many queries, and **wildcards** like `.` in search
patterns.

**The strongest sign** is a problem that asks you to look for **many words at once** in a grid or in a long text.

If you only ever ask "is this exact word present?", a set is simpler and just as fast.

## Worked problems

### LeetCode 208 · Implement Trie (Prefix Tree) (Medium)

Implement `insert`, `search` and `startsWith`. That is the class above. (Ours calls the last one `starts_with`, in Python style.)

**The detail to get right** is the difference between `search` and `startsWith`. Both walk the path, but only `search` checks the end-of-word marker.

The tests replay the problem's example, and compare with a plain set on random operations.

### LeetCode 1268 · Search Suggestions System (Medium)

You get a list of `products` and a `searchWord`. After each character of `searchWord` is typed, return up to three products that start with what has been typed so far. Choose the three
that come first alphabetically.

**The trie version stores, at every node, the first three products (alphabetically) that pass through it.**

- If we insert the products in sorted order, "the first three to pass through" are automatically the three alphabetically smallest.
- So each node just keeps a list, and stops adding when it has three.

**Then answering is a walk.** For each typed character, step to the child, and report its list. If a character has no child, that prefix matches nothing, and neither does any longer
one. So every remaining answer is empty.

```python
--8<-- "dsa/worked/l20_1.py:lc1268"
```

**Cost.** Sorting costs O(n log n) string comparisons. Building the trie costs O(total characters). Answering costs O(length of `searchWord`).

**A neat alternative without a trie:** sort the products. For each prefix, use binary search (lesson 12.2) to find the first product that is at least as large as the prefix. Then take
up to three products from there that start with it. Our tests use that as the independent check.

### LeetCode 211 · Design Add and Search Words Data Structure (Medium)

Design a `WordDictionary` with `addWord(word)` and `search(word)`. The search word can contain `.`, which matches any single letter.

**Adding** is ordinary trie insertion.

**Searching** becomes a small recursive function over positions in the word and nodes in the trie:

- **At an ordinary letter,** follow that one child, if it exists.
- **At a `.`,** try every child (skip the end marker). Succeed if any of them leads to a match.
- **At the end of the word,** succeed only if the node marks the end of a word.

```python
--8<-- "dsa/worked/l20_1.py:lc211"
```

**Cost.** Without dots, a search is O(L). With dots, each `.` can branch into up to 26 children, so the worst case grows quickly with the number of dots. LeetCode limits searches to at
most two dots, which keeps it fast.

The tests compare the class with checking every stored word letter by letter.

### LeetCode 212 · Word Search II (Hard)

Given a grid of letters and a list of words, return every word that can be traced through the grid, by moving between neighbouring cells, without using a cell again within one word.

**Running the Word Search of lesson 16.2 once for each word works,** but it is much too slow when there are thousands of words. It explores the same paths again and again.

**Put all the words into one trie instead.** Then do a single backtracking search from each cell, walking the grid and the trie together. Only step to a neighbouring cell if its
letter is a child of the current trie node.

- Every path explored is a prefix of at least one word.
- Every prefix that several words share is explored once for all of them.

```python
--8<-- "dsa/worked/l20_1.py:lc212"
```

**Three details make it fast and correct:**

1. **Storing the whole word at its end node** means that we do not have to rebuild it from the path.
2. **Removing it with `pop` when found** reports each word once, even if it can be traced in several ways.
3. **When a trie node has nothing left below it, it is removed from its parent.** So later searches do not go into branches where every word has already been found.

The cell marking and unmarking is the same as in Word Search.

**Cost.** The worst case is still exponential in the word length. But in practice, the trie makes the search much smaller.

The tests compare it with a brute force that tries every path of cells for every word, on small grids.

## Mistakes people make

1. **Treating "the path exists" as "the word exists".** It makes `search("ca")` return true after inserting `car`. Check the end marker.
2. **Choosing an end marker that can appear as a character.** It breaks the trie for words that contain it.
3. **In wildcard search, forgetting to skip the end marker when trying every child.** It treats the marker as a letter.
4. **In Word Search II:** forgetting to unmark the cell, reporting the same word twice, or running a separate search for each word.

## Practice

--8<-- "practice-20.1.md"

## Check yourself

??? question "After inserting 'car' only, what do `search('ca')` and `starts_with('ca')` return?"
    False and True. The path exists, but no word ends at the 'a'.

??? question "Why is a trie lookup O(L) regardless of the number of stored words?"
    It follows one child for each character of the query. Finding a child in a dictionary is O(1) on average.

??? question "In Word Search II, why does removing finished branches of the trie speed things up?"
    Later searches no longer explore paths that can only lead to words already found.

## Follow-ups interviewers ask

??? question "What's the memory cost of a trie, and how can you reduce it?"
    Up to one node for each character of every word. Using dictionaries for children, instead of 26-slot lists, saves space for sparse alphabets. Compressing chains of
    single children (a radix tree) saves more.

??? question "How would you return the top 3 suggestions by popularity, not alphabetically?"
    Store at each node a small list of the best few words below it, and update it on insert. Then a query just walks the prefix and reads the list.

??? question "Why use a trie instead of a set of all prefixes?"
    Storing every prefix of a word of length L as a separate string costs about L²/2 characters, so long words get expensive. A trie shares common prefixes. It also
    supports walking character by character, which Word Search II needs.
<div class="done-box" data-lesson="20.1"></div>
