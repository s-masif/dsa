# 2.3 Best, worst, average and amortized cost

*Core · about 30 minutes · builds on [2.2](big-o.md)*

The same algorithm can be fast on one input and slow on another. Suppose you search a list for a value. If the value is first, the search is
immediate. If the value is last, or not in the list, the search is slow. So when we say how fast an algorithm is, we must also say *which* input
we mean.

This lesson does two things:

1. It separates the *best*, *worst* and *average* cases.
2. It explains *amortized* cost. This is the idea behind a fact that you have used since lesson 1.2: `list.append` is O(1), even though, from time to
   time, it copies the whole list.

## Where it starts

How long does it take to find a value in an unsorted list, if you check the items from left to right?

```python
--8<-- "dsa/u02_counting.py:linear-search"
```

It depends on *where the value is*. On lists of the same length, the same function can make 1 comparison or n comparisons. One O(...) cannot describe
both. We must say *which input* we mean.

## Three questions, three answers

For a list of n items:

| Case | Input that causes it | Comparisons | Bound |
| --- | --- | --- | --- |
| Best | Target is the first item | 1 | O(1) |
| Worst | Target is last, or absent | n | O(n) |
| Average | Target equally likely at each position | (n + 1)/2 | O(n) |

The average case needs an **assumption about the inputs**. Here the assumption is: "the target is in the list, and each position is equally likely".
If you change the assumption, the average changes.

The worst case needs no assumption, and it is a guarantee. That is why interview answers are usually about the **worst case**.

??? question "Try it first: why is the average (n + 1)/2?"
    If the target is at position i (counting from 1), the search makes i comparisons. Take the average over the n equally likely positions:
    (1 + 2 + … + n)/n = (n(n + 1)/2)/n = (n + 1)/2.

The best case is rarely useful. Almost every algorithm is fast on some lucky input.

## Amortized cost: the cost per operation over a long run

**How a Python list stores its items.** A Python list keeps its items in one block of memory, with some free slots at the end. Usually, `append` only
fills the next free slot. That takes constant time.

**What happens when the block is full.** Then Python must get a bigger block and **copy every item** into it. For that one append, the cost is O(n).

So is `append` O(1) or O(n)? Neither answer is useful by itself. The useful question is: **what does a long series of appends cost in total?**

### A model we can count

This class grows like a list. To keep the arithmetic simple, it doubles its capacity each time it is full. It counts every item that it copies.

```python
--8<-- "dsa/u02_counting.py:dynarray"
```

Append 9 items, starting at capacity 1:

| Append number | Capacity before | Copies during this append | Capacity after |
| --- | --- | --- | --- |
| 1 | 1 | 0 | 1 |
| 2 | 1 (full) | 1 | 2 |
| 3 | 2 (full) | 2 | 4 |
| 4 | 4 | 0 | 4 |
| 5 | 4 (full) | 4 | 8 |
| 6, 7, 8 | 8 | 0 | 8 |
| 9 | 8 (full) | 8 | 16 |

Total copies: 1 + 2 + 4 + 8 = 15, for 9 appends.

**The general argument.** The copies always add up to 1 + 2 + 4 + …, and each term is a capacity that the array filled. That sum always stays below 2n
(lesson 3.2 shows why). So n appends cost:

- n writes (one for each new item), plus
- fewer than 2n copies.

That is fewer than 3n steps in total. Divided over n appends, it is a constant amount for each append: **O(1) amortized**. Our tests check this for every n
up to 3,000.

**Why the growth must be a multiple.** The array must grow by a **multiple** of its current size. Suppose it grew by a fixed amount instead, for example 10
more slots each time. Then the copies would be 10 + 20 + 30 + … up to n, which adds up to about n²/20. Each append would then cost O(n) on average.

CPython does not exactly double. When you measure with `sys.getsizeof`, its capacity grows by about one eighth each time (a factor of approximately 1.125).
Any growth by a constant *factor* still gives O(1) amortized appends. Only the constant changes.

### Amortized isn't average

These two words sound similar, but they mean different things:

- **Average case** takes the average over *possible inputs*. It needs an assumption about the inputs.
- **Amortized** takes the average over a *series of operations* on one input. It is a guarantee: whatever you append, n appends cost O(n) in total.

## Where these ideas reappear

| Idea | Where |
| --- | --- |
| Worst case on a bad input order | Quicksort with a bad pivot (lesson 15.3) |
| Average case under an assumption | Hash table lookups (lesson 5.1) |
| Amortized analysis | Sliding window pointers (7.2), monotonic stack (10.3), Union-Find (23.1) |

## Check yourself

??? question "What's the worst case of `x in my_set`, and why do we still call it O(1)?"
    The worst case is O(n), if many items collide in the hash table. We call it average O(1), because with the built-in hashes, collisions are rare. The exact
    answer is "average O(1)".

??? question "A stack supports push and pop, plus `pop_all` which pops every item. Can `pop_all` be expensive yet the total cost of n operations still O(n)?"
    Yes. Each item is pushed once, and it can be popped at most once, by `pop` or by `pop_all`. So n operations pop at most n items in total. That is O(n) for
    all of them, or O(1) amortized for each. This argument, "each item is handled at most once", is the centre of lessons 7.2 and 10.3.

<div class="done-box" data-lesson="2.3"></div>
