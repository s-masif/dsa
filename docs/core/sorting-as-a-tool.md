# 13.1 Sorting as a tool and custom keys

*Core · about 25 minutes · builds on [4.1](arrays.md), [2.2](../foundations/big-o.md)*

**You already know** that `sorted` costs O(n log n), and several techniques (two pointers, binary search) that need
sorted input.

**After this lesson you'll be able to** sort by any rule with `key`, rely on stability, and recognise when sorting first
turns a hard problem into an easy one. How sorting works inside comes later (lessons 15.1 to 15.4).

## The problem

Many questions are hard on scrambled data and easy on ordered data: "are any two items close?", "do any two meetings
overlap?", "which pair sums to x?". If n is up to 10⁵, an O(n log n) sort followed by an O(n) pass is fast, while
comparing all pairs isn't.

## Sorting by a key

`sorted(items, key=f)` orders items by `f(item)`. The key function is called once per item.

```pycon
>>> words = ["pear", "fig", "banana", "kiwi"]
>>> sorted(words, key=len)
['fig', 'pear', 'kiwi', 'banana']
>>> people = [("ana", 31), ("bo", 25), ("cy", 31)]
>>> sorted(people, key=lambda p: p[1])                 # by age
[('bo', 25), ('ana', 31), ('cy', 31)]
>>> sorted(people, key=lambda p: (-p[1], p[0]))        # age descending, then name
[('ana', 31), ('cy', 31), ('bo', 25)]
```

- **Tuples as keys** sort by the first element, then break ties with the second, and so on.
- **Negate a number** to sort it descending inside a tuple key. For strings, sort twice or use `reverse=True`.
- `list.sort()` sorts in place and returns `None`; `sorted()` returns a new list.

## Stability

Python's sort is **stable**: items with equal keys keep their original relative order. In the `key=len` example,
`'pear'` stays before `'kiwi'` because it came first. Stability lets you sort by several criteria in passes,
**least important first**:

```pycon
>>> rows = [("b", 2), ("a", 1), ("b", 1), ("a", 2)]
>>> rows.sort(key=lambda r: r[1])   # secondary key first
>>> rows.sort(key=lambda r: r[0])   # then primary key
>>> rows
[('a', 1), ('a', 2), ('b', 1), ('b', 2)]
```

## What sorting buys you

| After sorting | You can |
| --- | --- |
| Equal items are adjacent | Find duplicates or group items in one pass |
| Closest values are neighbours | Find the minimum difference by checking neighbours only |
| Order is known | Use two pointers (6.1) or binary search (12.x) |
| Intervals ordered by start | Detect and merge overlaps in one pass (13.2) |

```pycon
>>> nums = [40, 11, 25, 9, 31]
>>> s = sorted(nums)
>>> min(b - a for a, b in zip(s, s[1:]))   # closest pair must be neighbours after sorting
2
```

## Common mistakes

- `x = x.sort()` sets x to `None`.
- Sorting inside a loop that runs n times: O(n² log n).
- Forgetting that sorting **loses original positions**: if the answer needs indices, sort pairs
  `(value, index)` or sort indices by value: `sorted(range(n), key=nums.__getitem__)`.

## When to reach for it

- The answer doesn't depend on the original order (or you can carry indices along).
- Pair, neighbour, overlap, grouping or "closest" questions.
- n is large enough that O(n²) is too slow but O(n log n) fits.

## Practice

--8<-- "practice-13.1.md"

## Quick check

??? question "Sort a list of (name, score) pairs by score descending, breaking ties by name ascending."
    `sorted(pairs, key=lambda p: (-p[1], p[0]))`.

??? question "Why is checking only neighbours enough to find the smallest difference in a sorted list?"
    For a ≤ b ≤ c, the difference c − a is at least both b − a and c − b, so a non-neighbouring pair is never closer
    than some neighbouring pair.

<div class="done-box" data-lesson="13.1"></div>
