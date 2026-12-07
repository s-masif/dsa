# 5.1 Hash maps and sets

*Core · about 35 minutes · builds on [4.1](arrays.md), [3.3](../foundations/invariants-and-induction.md)*

**You already know** that array indexing is O(1) because the position of slot i can be computed, and that searching
an unsorted array is O(n).

**After this lesson you'll be able to** explain how a hash map finds a key almost instantly, say what that costs, and use a set or
dict to replace a slow inner search.

## The problem

**Two Sum:** given a list `nums` and a `target`, return the indices of two different positions whose values add up to
`target`. The brute force tries every pair:

```python
--8<-- "dsa/u05_hashing.py:two-sum-brute"
```

That's O(n²). Where is the waste? For each `j`, the inner loop is really asking one question: **"is the value
`target - nums[j]` somewhere earlier, and where?"** It answers by scanning. If we could answer "is this value here?"
in O(1), the whole thing would be O(n).

## The idea: compute where a key lives

Arrays are fast because you jump straight to slot i. A **hash map** makes any key behave like an index:

1. A **hash function** turns the key into a whole number: `hash("cat")`.
2. That number, modulo the number of slots, picks a **bucket**: `hash(key) % len(buckets)` (lesson 3.5).
3. The key and its value are stored in that bucket. To look the key up later, compute the same bucket and look only
   there.

Different keys can land in the same bucket: a **collision**. The simplest fix is to let each bucket hold a short list
of pairs. As long as buckets stay short, a lookup checks only a few pairs.

```python
--8<-- "dsa/u05_hashing.py:hashmap"
```

When the map holds more than twice as many pairs as it has buckets, it doubles the bucket array and re-inserts
everything, just like a dynamic array growing (lesson 2.3), so the occasional regrowth costs O(1) amortized. The
test suite checks this class against Python's `dict` on 5,000 random operations. Python's real `dict` uses a
different collision strategy (open addressing) and is written in C, but the costs are the same in O-notation.

### Why keys must not change

The bucket is computed from the key's hash when it's stored. If the key could change afterwards, its hash would
change and lookups would search the wrong bucket. That's why lists can't be dict keys or set members while tuples and
strings can (lesson 1.1).

### Costs

| Operation | Average | Worst case |
| --- | --- | --- |
| `d[key]`, `key in d`, `d[key] = v`, `del d[key]` | O(1) | O(n), if every key collides |
| Same for `set` | O(1) | O(n) |
| Build from n items | O(n) | O(n²) |

The average needs one assumption: the hash spreads keys evenly over buckets. For built-in types this holds in
practice, so interviews accept "O(1) average". Extra space is O(n) for n keys.

## Solving Two Sum

Walk left to right and remember every value seen so far, with its index. For each new value `x`, the partner we need
is `target - x`; one dict lookup tells us whether it appeared earlier.

<div class="stepper" data-trace="two-sum"></div>

```python
--8<-- "dsa/u05_hashing.py:two-sum"
```

**Invariant** (lesson 3.3): at the start of iteration `j`, `index_of` holds every value in `nums[0:j]` with an index
where it occurs. So if a valid pair `(i, j)` with `i < j` exists, the check at step `j` finds it.

The order of the two lines inside the loop matters: checking **before** storing guarantees we never pair `x` with
itself. With `nums = [3, 2, 4]` and `target = 6`, storing first would return `[0, 0]`.

**Time and memory:** n iterations, each O(1) on average: **O(n) time, O(n) extra space.** We traded memory for time.

## The set version: "have I seen this?"

When you only need *whether* something appeared, not where, use a set:

```python
--8<-- "dsa/u05_hashing.py:contains-duplicate"
```

## Common mistakes

| Mistake | What goes wrong |
| --- | --- |
| Storing before checking in Two Sum | An element can pair with itself |
| `if d[key]:` to test presence | Raises `KeyError` if absent, and is False for value 0 |
| Using a list as a key | `TypeError: unhashable type: 'list'`; use `tuple(lst)` |
| Assuming dict lookups are free | Hashing a long string key is O(length of the key) |
| Calling a hash solution "O(1) space" | The map grows with the input: O(n) extra space |

```pycon
>>> d = {"a": 0}
>>> "a" in d, d.get("b", "absent")
(True, 'absent')
>>> {(1, 2): "tuple keys work"}[(1, 2)]
'tuple keys work'
```

## When to reach for it

Clues that point to a hash map or set:

- An inner loop that **searches** for a value: replace it with a lookup.
- "**Have I seen** this before?", "**first repeated** …", "**any duplicate**".
- "Find a **pair** / **complement** with a property" in an **unsorted** array.
- Grouping or counting items by a **key** (next lesson).

Clues against: the input is **sorted** and you need O(1) extra space (two pointers, lesson 6.1), or you need items **in
order** (sorting, heaps, or balanced trees).

## Practice

--8<-- "practice-5.1.md"

## Quick check

??? question "Why does Two Sum store `x` only after checking for its partner?"
    So the lookup only sees earlier positions. Otherwise, when `target` is twice `x`, `x` would match itself.

??? question "What's the worst-case time of the hash-based Two Sum, and when could it happen?"
    O(n²): if every value hashed to the same bucket, each lookup would scan all earlier values. With built-in hashes
    this doesn't happen in practice, so we say O(n) on average.

<div class="done-box" data-lesson="5.1"></div>
