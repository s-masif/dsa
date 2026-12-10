# 12.3 Binary search on the answer

*Core · about 70 minutes · builds on [12.2](bounds.md)*

So far we've used binary search to look for something inside a sorted list. This lesson uses it in a way that surprises
most people the first time: to search for the *answer* to a problem, when the answer is a number and you have no list
at all. It's one of the most useful ideas in the whole handbook, because it turns a large class of "find the smallest x
such that…" problems into a short loop around a simple check.

The second half of the lesson returns to lists, but lists that aren't quite sorted: sorted lists that have been rotated.
The common thread is the same as in lesson 12.2. Binary search doesn't need sorted data; it needs a question whose
answers split cleanly into two sides, so that one comparison can throw half the possibilities away.

## A problem with no list to search

Koko has piles of bananas and `h` hours before the guards return. Each hour she picks one pile and eats up to k bananas
from it; if the pile has fewer than k left, she finishes it and waits for the next hour. So a pile of p bananas takes
⌈p / k⌉ hours. What's the *smallest* eating speed k that lets her finish every pile in time?

You could try k = 1, 2, 3, … until one works. Each try costs O(n) for n piles, and k might have to go up to the largest
pile, so that's O(n × largest pile), far too slow when piles hold a billion bananas.

## The idea: the answers themselves are sorted

Ask a yes/no question about a candidate answer: *can Koko finish at speed k?* Now notice that if speed k works, every
faster speed also works, since eating faster never takes more hours on any pile. So over k = 1, 2, 3, … the answers look
like this:

```text
k:          1    2    3    4    5    6 ...
finishes?   no   no   no   yes  yes  yes
```

That's a row of "no" followed by a row of "yes", and we want the first "yes". It's exactly the boundary search of lesson
12.2, run over a range of numbers instead of positions in a list. Here is that search, written once so it can be reused:

```python
--8<-- "dsa/u12_binary_search.py:first-true"
```

And here is Koko's problem using it. The check is a single pass over the piles.

```python
--8<-- "dsa/u12_binary_search.py:koko"
```

`(p + k − 1) // k` computes ⌈p / k⌉ with whole numbers only. Using `math.ceil(p / k)` would go through floating point,
which can round wrongly when the numbers get large. The search range is 1 to the largest pile, because at that speed
every pile takes exactly one hour, and the problem promises at least that many hours. The check costs O(n), and the
search needs O(log M) checks, where M is the largest pile, so the whole thing is **O(n log M)**. The tests compare it
with trying every speed.

## The recipe

Binary search on the answer always has the same three parts, and it's worth checking each one explicitly before you
write code.

First, a *check* `ok(x)`: given one candidate answer, decide whether it's good enough. The check is usually a simple
greedy pass or a count, and it must be fast, typically O(n).

Second, *monotonicity*: once `ok(x)` is true, it stays true for every larger x (or, for "largest x" questions, once it's
false it stays false). If this fails, binary search silently returns nonsense, so say out loud why it holds.

Third, a *range* that surely contains the answer: a low end that's definitely not too large, and a high end that
definitely works. Picking these carefully avoids off-by-one errors and is often half the reasoning.

## The kinds of answer-search problems

### Minimise the maximum

"Split into k parts so that the largest part is as small as possible", "the smallest capacity that ships everything in d
days", "the slowest speed that finishes in time". The candidate is the limit on the largest part, and the check asks
whether the work can be done without any part going over that limit. The two worked problems below are both this kind,
and they share the same greedy check.

### Maximise the minimum

The mirror image: "place k objects so the smallest gap between them is as large as possible". The candidate is a minimum
gap, and the check asks whether k objects fit with at least that gap. Here "yes" comes first and "no" after, so you search
for the *last* "yes", which is the first "no" minus one.

### A threshold hidden in the story

Sometimes the problem doesn't sound like an optimisation, but a threshold is hiding in it: "the earliest day on which
something becomes possible", "the smallest k for which a property holds". If the property, once true, stays true as k
grows, binary search over k works, provided each check is cheap.

### Rotated and partly sorted lists

A different branch of the family returns to lists. A sorted list of distinct values that has been rotated at an unknown
point, like `[4, 5, 6, 7, 0, 1, 2]`, isn't sorted. But around any middle position, at least one of the two halves *is*
sorted, and that's enough to decide which half to keep. The last two worked problems below are this kind.

## Spotting it in a problem

The strongest signal is a question asking for the **minimum** value that is "**enough**", or the **maximum** value that is
"**still allowed**", together with a **large range** of possible answers (up to 10⁹, say) and a check you could write in
O(n). Phrases like "minimum speed", "least capacity", "smallest largest sum", "maximise the minimum distance" and
"within D days" are all strong hints. If you find yourself thinking "if I knew the answer, checking it would be easy",
that's binary search on the answer.

## Worked problems

### LeetCode 1011 · Capacity To Ship Packages Within D Days (Medium)

Packages with weights `weights` must be shipped in the given order. Each day the ship is loaded with packages from the
front of the line, without going over its capacity. What's the least capacity that ships everything within `days` days?
For weights 1 to 10 and 5 days the answer is 15.

Start with the check. Given a capacity, how many days does shipping take? Load each day as fully as possible, in order,
and start a new day when the next package doesn't fit. That greedy rule is the best possible: putting fewer packages on a
day can only push more work onto later days. Then the check is "does this take at most `days` days?".

Monotonic? Yes: a bigger ship never needs more days. The range? The capacity must be at least the heaviest package,
otherwise that package can never be shipped, and the total weight is always enough, since it ships everything in one day.
So we search for the first capacity in that range for which the check says yes.

```python
--8<-- "dsa/worked/l12_3.py:parts-needed"
```

```python
--8<-- "dsa/worked/l12_3.py:lc1011"
```

The check is O(n), and the search makes O(log(total weight)) checks, so the time is O(n log S) where S is the sum of the
weights, with O(1) extra memory. The tests compare it with trying every capacity from the heaviest package upwards.

### LeetCode 410 · Split Array Largest Sum (Hard)

Split `nums` (non-negative numbers) into `k` non-empty contiguous parts so that the largest part-sum is as small as
possible, and return that smallest largest sum. For `[7,2,5,10,8]` and k = 2 the answer is 18, from `[7,2,5]` and
`[10,8]`.

This is Hard on LeetCode, and it's worth seeing that it's the *same problem* as the previous one with different words. The
parts are the days, the part-sums are the daily loads, and "the largest part-sum" is the ship's capacity. So the same
greedy check works: given a limit, how few parts do we need if each part's sum stays within the limit? If that's at most
k, the limit is achievable.

There's one subtlety. The problem asks for *exactly* k parts, while the check counts the *fewest* parts. That's fine:
if we can do it in fewer than k parts, we can always split a part further (each part has at least one item, and there are
at least k items), and splitting never raises the largest sum. So "fewest parts ≤ k" is the right test.

```python
--8<-- "dsa/worked/l12_3.py:lc410"
```

The time is O(n log S) again. The other well-known solution is dynamic programming over "best split of the first i items
into j parts", which is O(k·n²); binary search on the answer is both faster and shorter here. The tests compare this
function with exactly that dynamic programming solution, written independently, on random inputs that include zeros.

### LeetCode 153 · Find Minimum in Rotated Sorted Array (Medium)

A sorted list of distinct values has been rotated, so `[0,1,2,4,5,6,7]` might have become `[4,5,6,7,0,1,2]`. Find the
minimum in O(log n).

The minimum is right after the "drop", the one place where a value is smaller than the one before it (or at position 0 if
there's no drop). Compare `nums[mid]` with the last item of the range, `nums[hi]`. If `nums[mid]` is larger, then
somewhere between them the values must drop, so the minimum is to the right of `mid`. Otherwise `mid..hi` is sorted, so
the minimum is at `mid` or to its left, and `mid` must stay in the range.

```python
--8<-- "dsa/u12_binary_search.py:rotated-min"
```

It's the boundary template: `while lo < hi`, with `lo = mid + 1` on one side and `hi = mid` on the other. O(log n) time,
O(1) memory. Comparing with `nums[hi]` rather than `nums[lo]` is the detail that makes it work for a list that isn't
rotated at all: with `nums[lo]` you'd need a special case. The tests compare it with `min` on 3,000 random rotations.

### LeetCode 33 · Search in Rotated Sorted Array (Medium)

Same kind of list, but now search for a `target` and return its position, or −1, in O(log n).

Around any `mid`, one half is sorted. If `nums[lo] <= nums[mid]`, the left half `lo..mid` is sorted; otherwise the right
half `mid..hi` is. In a sorted half, it's easy to tell whether the target lies inside it: just compare with its two ends.
If the target is inside the sorted half, search there; if not, it can only be in the other half.

```python
--8<-- "dsa/u12_binary_search.py:rotated-search"
```

The `<=` in `nums[lo] <= nums[mid]` matters. When `lo == mid`, the left "half" is a single item, which is trivially sorted,
and `<` would wrongly say it isn't. O(log n) time, O(1) memory, and the tests compare it with a plain search on 3,000
random rotations. With *repeated* values, the "which half is sorted" test can be fooled (`[1, 1, 1, 0, 1]` looks sorted on
both sides), and the worst case becomes O(n); that's a separate LeetCode problem.

## Mistakes people make

Searching a range that doesn't contain the answer gives a wrong result, so make sure the high end definitely works (for
Koko, the largest pile; for shipping, the total weight). A check that isn't monotonic makes binary search return garbage
silently. Float division for ceilings causes rounding errors on large inputs. In the rotated search, `<` instead of `<=`
fails when `lo == mid`. And in "maximise the minimum" problems, forgetting that the "yes" side comes first leads to
searching for the wrong boundary.

## Practice

--8<-- "practice-12.3.md"

## Check yourself

??? question "Why is 'can finish at speed k' monotonic?"
    A faster speed never takes more hours on any pile, so if speed k finishes in time, so does every larger speed.

??? question "In find_min_rotated, why `hi = mid` and not `hi = mid − 1`?"
    When `nums[mid] <= nums[hi]`, `mid` itself may be the minimum, so it has to stay in the range.

??? question "Split Array asks for exactly k parts, but the check counts the fewest parts. Why is that fine?"
    With fewer than k parts you can split a part further without raising the largest sum, as long as there are at
    least k items, which the problem guarantees.

## Follow-ups interviewers ask

??? question "How do you know binary search on the answer applies?"
    The yes/no test must flip exactly once as the guess grows: all 'no' then all 'yes' (or the reverse). If larger speeds always work when a smaller one
    does, that holds.

??? question "What are the search bounds for Koko?"
    Speed 1 always fits as a lower bound, and the largest pile is enough as an upper bound, since then every pile takes one hour.

??? question "What's the cost of Split Array Largest Sum this way?"
    O(n log S), where S is the sum of the values: one greedy O(n) check per step of a binary search over the range from the largest value to the total.
<div class="done-box" data-lesson="12.3"></div>
