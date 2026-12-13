# 12.3 Binary search on the answer

*Core · about 70 minutes · builds on [12.2](bounds.md)*

So far, we used binary search to look for something inside a sorted list. This lesson uses it in a way that surprises most people the first time: to
search for the *answer* to a problem, when the answer is a number and there is no list at all.

It is one of the most useful ideas in the whole handbook. It changes a large class of "find the smallest x such that…" problems into a short loop around
a simple check.

The second half of the lesson returns to lists, but to lists that are not quite sorted: sorted lists that have been rotated.

The common idea is the same as in lesson 12.2. **Binary search does not need sorted data.** It needs a question whose answers split cleanly into two sides,
so that one comparison can throw away half of the possibilities.

## A problem with no list to search

Koko has piles of bananas, and `h` hours before the guards come back. Each hour, she chooses one pile and eats up to k bananas from it. If the pile has fewer
than k left, she finishes it and waits for the next hour. So a pile of p bananas takes ⌈p / k⌉ hours (⌈y⌉ means y rounded up). What is the *smallest* eating
speed k that lets her finish every pile in time?

**The slow way.** Try k = 1, 2, 3, … until one works. Each try costs O(n) for n piles, and k might have to go up to the largest pile. So that is
O(n × largest pile). That is far too slow when piles hold a billion bananas.

## The idea: the answers themselves are sorted

Ask a yes/no question about a candidate answer: *can Koko finish at speed k?*

Now notice: **if speed k works, every faster speed also works**, because eating faster never takes more hours on any pile. So over k = 1, 2, 3, …, the answers
look like this:

```text
k:          1    2    3    4    5    6 ...
finishes?   no   no   no   yes  yes  yes
```

That is a row of "no" followed by a row of "yes", and we want the first "yes". It is exactly the boundary search of lesson 12.2, run over a range of numbers
instead of positions in a list. Here is that search, written once so that it can be used again:

```python
--8<-- "dsa/u12_binary_search.py:first-true"
```

And here is Koko's problem with it. The check is a single pass over the piles.

```python
--8<-- "dsa/u12_binary_search.py:koko"
```

What each important part does:

- **`(p + k − 1) // k`** calculates ⌈p / k⌉ with whole numbers only. `math.ceil(p / k)` would go through floating point, which can round wrongly when the numbers are
  large.
- **The search range is 1 to the largest pile.** At the largest pile's speed, every pile takes exactly one hour, and the problem promises at least that many hours.

**Cost.** The check costs O(n). The search needs O(log M) checks, where M is the largest pile. So the whole thing is **O(n log M)**.

The tests compare it with trying every speed.

## The recipe

Binary search on the answer always has the same three parts. Check each one explicitly before you write code.

1. **A check `ok(x)`.** Given one candidate answer, decide whether it is good enough. The check is usually a simple greedy pass or a count, and it must be fast,
   typically O(n).
2. **Monotonicity.** When `ok(x)` is true, it stays true for every larger x. (For "largest x" questions: when it is false, it stays false.) If this fails, binary
   search returns nonsense, without any warning. So say out loud why it holds.
3. **A range that surely contains the answer.** A low end that is certainly not too large, and a high end that certainly works. Choosing these carefully avoids
   off-by-one errors. It is often half of the reasoning.

## The kinds of answer-search problems

### Minimise the maximum

Examples: "split into k parts so that the largest part is as small as possible", "the smallest capacity that ships everything in d days", "the slowest speed that
finishes in time".

- The candidate is the limit on the largest part.
- The check asks whether the work can be done without any part going over that limit.

The two worked problems below are both this kind, and they share the same greedy check.

### Maximise the minimum

The mirror image. Example: "place k objects so that the smallest gap between them is as large as possible".

- The candidate is a minimum gap.
- The check asks whether k objects fit with at least that gap.

Here "yes" comes first and "no" comes after. So you search for the *last* "yes", which is the first "no" minus one.

### A threshold hidden in the story

Sometimes the problem does not sound like an optimisation, but a threshold is hidden in it. Examples: "the earliest day on which something becomes possible", "the
smallest k for which a property holds".

If the property, once true, stays true as k grows, binary search over k works, provided that each check is cheap.

### Rotated and partly sorted lists

A different branch of the family returns to lists. Take a sorted list of different values that has been *rotated* at an unknown point, like `[4, 5, 6, 7, 0, 1, 2]`.
It is not sorted. But around any middle position, at least one of the two halves *is* sorted. That is enough to decide which half to keep.

The last two worked problems below are this kind.

## Spotting it in a problem

**The strongest sign** has three parts together:

- a question that asks for the **minimum** value that is "**enough**", or the **maximum** value that is "**still allowed**";
- a **large range** of possible answers (up to 10⁹, for example);
- a check that you could write in O(n).

Words like "minimum speed", "least capacity", "smallest largest sum", "maximise the minimum distance" and "within D days" are all strong hints.

If you think "if I knew the answer, checking it would be easy", that is binary search on the answer.

## Worked problems

### LeetCode 1011 · Capacity To Ship Packages Within D Days (Medium)

Packages with weights `weights` must be shipped in the given order. Each day, the ship is loaded with packages from the front of the line, without going over its
capacity. What is the least capacity that ships everything within `days` days? For weights 1 to 10 and 5 days, the answer is 15.

**Step 1: the check.** Given a capacity, how many days does shipping take?

- Load each day as fully as possible, in order.
- Start a new day when the next package does not fit.

That greedy rule is the best possible: putting fewer packages on a day can only push more work onto later days. So the check is "does this take at most `days` days?".

**Step 2: monotonic?** Yes. A bigger ship never needs more days.

**Step 3: the range.**

- The capacity must be at least the heaviest package. Otherwise, that package can never be shipped.
- The total weight is always enough, because it ships everything in one day.

So we search for the first capacity in that range for which the check says yes.

```python
--8<-- "dsa/worked/l12_3.py:parts-needed"
```

```python
--8<-- "dsa/worked/l12_3.py:lc1011"
```

**Cost.** The check is O(n), and the search makes O(log(total weight)) checks. So the time is O(n log S), where S is the sum of the weights, with O(1) extra memory.

The tests compare it with trying every capacity from the heaviest package upwards.

### LeetCode 410 · Split Array Largest Sum (Hard)

Split `nums` (non-negative numbers) into `k` non-empty contiguous parts so that the largest part-sum is as small as possible. Return that smallest largest sum. For
`[7,2,5,10,8]` and k = 2, the answer is 18, from `[7,2,5]` and `[10,8]`.

**This is the *same problem* as the previous one, with different words.** It is rated Hard on LeetCode, so it is worth seeing the match:

| Ship packages | Split array |
| --- | --- |
| days | parts |
| a day's load | a part-sum |
| the ship's capacity | the largest part-sum |

So the same greedy check works: given a limit, how few parts do we need if each part's sum stays within the limit? If that is at most k, the limit is achievable.

**One subtlety.** The problem asks for *exactly* k parts, but the check counts the *fewest* parts. That is fine:

1. Suppose that we can do it in fewer than k parts.
2. Then we can always split a part further, because each part has at least one item, and there are at least k items.
3. Splitting never raises the largest sum.

So "fewest parts ≤ k" is the correct test.

```python
--8<-- "dsa/worked/l12_3.py:lc410"
```

**Cost.** O(n log S) again.

The other well-known solution is dynamic programming over "best split of the first i items into j parts", which is O(k·n²). Binary search on the answer is both faster
and shorter here.

The tests compare this function with exactly that dynamic programming solution, written separately, on random inputs that include zeros.

### LeetCode 153 · Find Minimum in Rotated Sorted Array (Medium)

A sorted list of different values has been rotated. For example, `[0,1,2,4,5,6,7]` might have become `[4,5,6,7,0,1,2]`. Find the minimum in O(log n).

**Where the minimum is.** It is right after the "drop": the one place where a value is smaller than the value before it. (If there is no drop, it is at position 0.)

**The comparison.** Compare `nums[mid]` with the last item of the range, `nums[hi]`:

- **`nums[mid]` is larger:** somewhere between them, the values must drop. So the minimum is to the right of `mid`.
- **Otherwise:** `mid..hi` is sorted. So the minimum is at `mid` or to its left, and `mid` must stay in the range.

```python
--8<-- "dsa/u12_binary_search.py:rotated-min"
```

It is the boundary template: `while lo < hi`, with `lo = mid + 1` on one side and `hi = mid` on the other.

**Cost.** O(log n) time and O(1) memory.

**Compare with `nums[hi]`, not `nums[lo]`.** That detail makes it work for a list that is not rotated at all. With `nums[lo]`, you would need a special case.

The tests compare it with `min` on 3,000 random rotations.

### LeetCode 33 · Search in Rotated Sorted Array (Medium)

The same kind of list, but now search for a `target` and return its position, or −1, in O(log n).

**The idea.** Around any `mid`, one half is sorted:

- If `nums[lo] <= nums[mid]`, the left half `lo..mid` is sorted.
- Otherwise, the right half `mid..hi` is sorted.

In a sorted half, it is easy to tell whether the target is inside it: just compare it with the two ends of that half. If the target is inside the sorted half, search
there. If not, it can only be in the other half.

```python
--8<-- "dsa/u12_binary_search.py:rotated-search"
```

**The `<=` in `nums[lo] <= nums[mid]` is important.** When `lo == mid`, the left "half" is a single item, which is sorted. `<` would wrongly say that it is not.

**Cost.** O(log n) time and O(1) memory. The tests compare it with a plain search on 3,000 random rotations.

**With *repeated* values,** the "which half is sorted" test can be fooled: `[1, 1, 1, 0, 1]` looks sorted on both sides. Then the worst case becomes O(n). That is a
separate LeetCode problem.

## Mistakes people make

1. **Searching a range that does not contain the answer.** That gives a wrong result. Make sure that the high end certainly works: for Koko, the largest pile; for
   shipping, the total weight.
2. **A check that is not monotonic.** Then binary search returns garbage, with no warning.
3. **Float division for ceilings.** It causes rounding errors on large inputs.
4. **In the rotated search, `<` instead of `<=`.** It fails when `lo == mid`.
5. **In "maximise the minimum" problems, forgetting that the "yes" side comes first.** That leads to a search for the wrong boundary.

## Practice

--8<-- "practice-12.3.md"

## Check yourself

??? question "Why is 'can finish at speed k' monotonic?"
    A faster speed never takes more hours on any pile. So if speed k finishes in time, so does every larger speed.

??? question "In find_min_rotated, why `hi = mid` and not `hi = mid − 1`?"
    When `nums[mid] <= nums[hi]`, `mid` itself may be the minimum. So it must stay in the range.

??? question "Split Array asks for exactly k parts, but the check counts the fewest parts. Why is that fine?"
    With fewer than k parts, you can split a part further without raising the largest sum, as long as there are at least k items. The problem guarantees that.

## Follow-ups interviewers ask

??? question "How do you know binary search on the answer applies?"
    The yes/no test must change exactly once as the guess grows: all 'no', then all 'yes' (or the reverse). If larger speeds always work when a smaller one does,
    that holds.

??? question "What are the search bounds for Koko?"
    Speed 1 is always a safe lower bound. The largest pile is enough as an upper bound, because then every pile takes one hour.

??? question "What's the cost of Split Array Largest Sum this way?"
    O(n log S), where S is the sum of the values: one greedy O(n) check for each step of a binary search over the range from the largest value to the total.
<div class="done-box" data-lesson="12.3"></div>
