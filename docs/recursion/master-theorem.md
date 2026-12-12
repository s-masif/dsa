# 15.2 Recurrences and the Master theorem

*Core · about 45 minutes · builds on [3.2](../foundations/sums.md), [14.2](recursion-trees.md), [15.1](merge-sort.md)*

In the last two lessons, we found the cost of recursive functions by drawing their recursion trees and adding up the work, level by level. That method always works,
and it is the one to use first.

This lesson gives it two more tools:

- a short notation, the *recurrence*;
- a shortcut for the most common shape of recurrence, the *Master theorem*.

Together, they let you state the cost of a divide-and-conquer algorithm in one line, and check your answer in a second way.

Interviews rarely ask you to quote the Master theorem. But they often ask "what is the time complexity, and why?" for a recursive solution that you have just written.
A recurrence is the clearest way to answer. So treat this lesson as a way to make your explanations exact, not as a formula to memorise.

## Recurrences describe recursive cost

Let T(n) be the time that a recursive algorithm takes on an input of size n.

Merge sort makes two calls on inputs of size n/2. It does about n work outside those calls, to split and merge. So

\[
T(n) = 2\,T(n/2) + n, \qquad T(1) = 1 .
\]

Every recursive algorithm gives an equation like this. You only need to count three things:

1. how many recursive calls each call makes;
2. how big their inputs are;
3. how much work is done outside the calls.

Here are the recurrences of algorithms that you have already met, with their solutions:

| Algorithm | Recurrence | Solution |
| --- | --- | --- |
| Binary search | T(n) = T(n/2) + 1 | O(log n) |
| Fast power | T(n) = T(n/2) + 1 | O(log n) |
| Merge sort | T(n) = 2T(n/2) + n | O(n log n) |
| Visiting a balanced tree | T(n) = 2T(n/2) + 1 | O(n) |
| Sum of a list, recursively | T(n) = T(n − 1) + 1 | O(n) |
| Naive Fibonacci | T(n) = T(n − 1) + T(n − 2) + 1 | O(1.62ⁿ) |

## Solving a recurrence by summing levels

The recursion tree changes a recurrence into a sum. Take T(n) = a·T(n/b) + f(n):

- **The root** does f(n) work.
- **The second level:** the root has a children, each on an input of size n/b, each doing f(n/b). So the second level does a·f(n/b).
- **The third level** has a² nodes, each doing f(n/b²).
- **And so on,** for about log_b n levels, until the inputs reach size 1.

At the bottom, there are a^(log_b n) leaves. A little algebra shows that a^(log_b n) equals n^(log_b a). That number, **n^(log_b a), is the total work of the leaves.** It is the
measuring stick that everything is compared with.

The level sums form a sequence. Only three things can happen to it:

| The level sums… | So the total is about… |
| --- | --- |
| *grow* from the top level to the bottom: the leaves dominate | the bottom level's work |
| stay *flat*: every level does the same work | one level's work × the number of levels |
| *shrink*: the root dominates | the root's work |

That is all that the Master theorem says, written carefully.

## The Master theorem

For recurrences of the form **T(n) = a·T(n/b) + f(n)**, with a ≥ 1 and b > 1, compare f(n) with n^(log_b a):

| Case | Condition | T(n) | What the tree looks like |
| --- | --- | --- | --- |
| 1 | f(n) grows polynomially slower than n^(log_b a) | Θ(n^(log_b a)) | level sums grow: the leaves dominate |
| 2 | f(n) = Θ(n^(log_b a)) | Θ(n^(log_b a) · log n) | every level costs the same |
| 3 | f(n) grows polynomially faster, and a·f(n/b) ≤ c·f(n) for some c < 1 | Θ(f(n)) | level sums shrink: the root dominates |

Three notes on the table:

- **"Polynomially" slower or faster** means by a factor of at least n^ε for some ε > 0, not only a log factor.
- **The extra condition in case 3** says that the level sums really do shrink geometrically.
- **Θ is used here, not O,** because the theorem gives the exact rate of growth, not only an upper limit (lesson 2.2).

**Now apply it.**

| Recurrence | a, b | Leaves n^(log_b a) | f(n) compared with the leaves | Case and answer |
| --- | --- | --- | --- | --- |
| Merge sort, 2T(n/2) + n | 2, 2 | n^(log₂ 2) = n | f(n) = n, the same | case 2, Θ(n log n) |
| Binary search, T(n/2) + 1 | 1, 2 | n^(log₂ 1) = n⁰ = 1 | f(n) = 1, the same | case 2, Θ(log n) |
| Visiting every node of a balanced tree, 2T(n/2) + 1 | 2, 2 | n | f(n) = 1, smaller | case 1, Θ(n) |
| 2T(n/2) + n² | 2, 2 | n | f(n) = n², larger | case 3, Θ(n²) |

## The kinds of recurrences you'll meet

**Halving with constant extra work,** T(n) = T(n/2) + O(1). This is binary search and fast power: O(log n).

**Halving with linear extra work,** T(n) = T(n/2) + O(n). It appears in quickselect, on average (lesson 15.3). It is case 3. The level sums are n, n/2, n/4, …, and they add up to
less than 2n. So the total is O(n). This surprises many people, who expect a log factor.

**Splitting in two with linear work,** T(n) = 2T(n/2) + O(n). This is merge sort, quicksort with good splits, and many tree algorithms: O(n log n).

**Splitting into more pieces than the size shrinks,** like T(n) = 3T(n/2) + O(n). This is case 1: the leaves dominate, which gives Θ(n^(log₂ 3)), about n^1.585. Karatsuba's
method for multiplying large numbers has exactly this recurrence. That is why it is faster than the O(n²) school method.

**Shrinking by subtraction,** like T(n) = T(n − 1) + O(1) or T(n) = 2T(n − 1) + O(1). These are outside the theorem, because the input does not shrink by a factor. Draw the tree:

- a single chain of n levels gives O(n) for the first;
- a full binary tree of depth n gives O(2ⁿ) for the second.

**Pieces of different sizes.** The theorem also does not apply here. An example is quicksort with an unlucky pivot, T(n) = T(n − 1) + O(n). The tree has n levels doing
n, n − 1, …, 1 work, which adds up to O(n²) (lesson 3.2).

## Worked examples

No LeetCode problems are tied to this lesson. It is a tool for analysing solutions, not a technique for solving them. Here it is applied to three solutions from earlier
lessons.

**Count of Smaller Numbers After Self (lesson 15.1).**

- The solution sorts pairs with merge sort, and does O(1) extra work for each item during each merge.
- So T(n) = 2T(n/2) + O(n): case 2, Θ(n log n).
- The extra counting does not change the recurrence. That is why the solution is as fast as merge sort itself.

**Find Peak Element (lesson 12.2).**

- Each step compares two items and keeps half of the range: T(n) = T(n/2) + O(1).
- Case 2 with a = 1: Θ(log n).

**Sort List (lesson 15.1).**

- Finding the middle takes O(n), and so does the merge. There are two recursive calls on halves.
- Again T(n) = 2T(n/2) + O(n), so Θ(n log n).
- Note: finding the middle of a linked list costs O(n), unlike an array, where it is O(1). But the merge already costs O(n), so the recurrence does not change.

## Spotting when to use it

- **Use a recurrence** whenever you explain the cost of a recursive solution.
- **Use the Master theorem** when the recurrence has the form a·T(n/b) + f(n), and you want a quick answer.
- **Use the tree otherwise,** and always when you are not sure.

In an interview, draw the first two or three levels and say "every level does n work, and there are log n levels". That is clearer than naming a case number.

## Mistakes people make

1. **Applying the theorem to recurrences that shrink by subtraction,** like T(n − 1). That gives nonsense. Draw the tree.
2. **Forgetting the work outside the recursive calls,** such as copying a slice. That changes f(n), and it can change the answer.
3. **Treating f(n) = n log n as "polynomially larger" than n.** That is wrong: a log factor is smaller than any n^ε. So the basic theorem's cases do not directly apply. (An
   extended version gives Θ(n log² n) for T(n) = 2T(n/2) + n log n.)
4. **Counting the leaves as n when a ≠ b.** That gives the wrong measuring stick. It is n^(log_b a).

## Check yourself

??? question "Solve T(n) = 4T(n/2) + n."
    a = 4, b = 2, so n^(log₂ 4) = n². f(n) = n is polynomially smaller: case 1, Θ(n²).

??? question "Why is T(n) = 2T(n/2) + 1 only O(n), not O(n log n)?"
    The levels cost 1, 2, 4, …, n. That is a doubling sum dominated by the leaves, and it adds up to less than 2n (lesson 3.2). Merge sort is different, because every
    level costs n.

??? question "Why is quickselect's average recurrence T(n) = T(n/2) + n only O(n)?"
    The level sums are n, n/2, n/4, …: a shrinking geometric series that adds up to less than 2n.

## Follow-ups interviewers ask

??? question "What's the cost of T(n) = 2T(n/2) + O(1)?"
    O(n): the leaves dominate. There are about n leaves, and the work above them shrinks geometrically going up.

??? question "When doesn't the Master theorem apply?"
    When the pieces are not equal fractions of n, like T(n) = T(n − 1) + n, which is O(n²). Or when the extra work is not a polynomial. Then draw the recursion tree.

??? question "What's T(n) = T(n/2) + O(1), and where does it appear?"
    O(log n). It is binary search: one half is thrown away each time, with constant work.
<div class="done-box" data-lesson="15.2"></div>
