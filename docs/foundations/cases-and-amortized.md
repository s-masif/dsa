# 2.3 Best, worst, average and amortized cost

*Core · about 30 minutes · builds on [2.2](big-o.md)*

The same algorithm can be fast on one input and slow on another. Searching a list for a value is instant if the value is first and
slow if it's last or missing. So when we say how fast an algorithm is, we have to say *which* input we mean. This lesson separates the best,
worst and average cases, and then explains *amortized* cost, the idea behind a fact you've relied on since lesson 1.2: `list.append` is O(1)
even though, now and then, it copies the whole list.

## Where it starts

How long does it take to find a value in an unsorted list by checking items left to right?

```python
--8<-- "dsa/u02_counting.py:linear-search"
```

It depends on *where the value is*. The same function, on lists of the same length, can take 1 comparison or n. A
single O(...) doesn't describe it; we need to say *which input* we mean.

## Three questions, three answers

For a list of n items:

| Case | Input that causes it | Comparisons | Bound |
| --- | --- | --- | --- |
| Best | Target is the first item | 1 | O(1) |
| Worst | Target is last, or absent | n | O(n) |
| Average | Target equally likely at each position | (n + 1)/2 | O(n) |

The average needs an **assumption about the inputs**, here "the target is present and equally likely to be anywhere".
If you change the assumption, the average changes. That's why interview answers are usually about the **worst
case**: it needs no assumption and it's a guarantee.

??? question "Try it first: why is the average (n + 1)/2?"
    If the target is at position i (counting from 1), the search makes i comparisons. Averaging over the n equally
    likely positions gives (1 + 2 + … + n)/n = (n(n + 1)/2)/n = (n + 1)/2.

The best case is rarely useful: almost every algorithm is fast on some lucky input.

## Amortized cost: the cost per operation over a long run

A Python list keeps its items in one block of memory with some spare room at the end. `append` normally just fills the
next spare slot, which is constant time. When the block is full, Python must get a bigger block and **copy every item
across**, which is O(n) for that one append.

So is `append` O(1) or O(n)? Both answers miss the point. The useful question is: **what does a long sequence of
appends cost in total?**

### A model we can count

This class grows the way a list does, but doubles the capacity each time so the arithmetic is simple. It counts every
item it copies.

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

Total copies: 1 + 2 + 4 + 8 = 15, for 9 appends. In general the copies add up to 1 + 2 + 4 + …, and that sum
always stays below 2n (lesson 3.2 shows why). So n appends cost less than n writes plus 2n copies, which is under 3n
steps in total. Spread over n appends, that's a constant amount each: **O(1) amortized**. Our tests check this
for every n up to 3,000.

The key is growing by a **multiple** of the current size. If the array grew by a fixed amount instead (say 10 more
slots each time), the copies would add up to about n²/20, and each append would cost O(n) on average.

CPython doesn't exactly double: measured with `sys.getsizeof`, its capacity grows by about one eighth (a factor of
roughly 1.125) each time. Any growth by a constant
*factor* still gives O(1) amortized appends; only the constant changes.

### Amortized isn't average

"Average case" averages over *possible inputs* and needs an assumption about them. "Amortized" averages over a
*sequence of operations* on one input and is a guarantee: no matter what you append, n appends cost O(n) in total.

## Where these ideas reappear

| Idea | Where |
| --- | --- |
| Worst case on a bad input order | Quicksort with a bad pivot (lesson 15.3) |
| Average case under an assumption | Hash table lookups (lesson 5.1) |
| Amortized analysis | Sliding window pointers (7.2), monotonic stack (10.3), Union-Find (23.1) |

## Check yourself

??? question "What's the worst case of `x in my_set`, and why do we still call it O(1)?"
    The worst case is O(n), if many items collide in the hash table. We call it average O(1) because with built-in
    hashes collisions are rare. Saying "average O(1)" is the precise answer.

??? question "A stack supports push and pop, plus `pop_all` which pops every item. Can `pop_all` be expensive yet the total cost of n operations still O(n)?"
    Yes. Each item is pushed once and can be popped at most once, whether by `pop` or `pop_all`. So n operations pop
    at most n items in total: O(n) overall, O(1) amortized per operation. This "each item is handled at most once"
    argument is the heart of lessons 7.2 and 10.3.

<div class="done-box" data-lesson="2.3"></div>
