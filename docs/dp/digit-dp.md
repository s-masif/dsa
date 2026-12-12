# 29.3 Digit DP: counting numbers up to N

*Extended · about 60 minutes · builds on [27.1](memoization.md), [3.4](../foundations/binary-and-bits.md)*

Some problems ask you to count numbers with a property:

- "How many numbers from 1 to N have no repeated digits?"
- "How many times does the digit 1 appear in all numbers up to N?"

When N is small, you can check every number. When N is up to 10⁹, you cannot. But you can build the numbers *digit by digit*, and notice that most of the choices are the same
again and again.

That is *digit DP*: a memoized recursion over the positions of N's digits. It counts all the numbers at once, instead of visiting each one.

It looks difficult at first because of one extra flag, usually called *tight*. This lesson explains that flag slowly. Then every digit-DP problem uses the same template, with a
different piece of extra state.

## The idea: fill in digits from the left

Write N with its digits, say N = 2 3 5. If we allow leading zeros, every number from 0 to 235 can be written with exactly three digits: 007, 042, 199, 235. So counting numbers up to
N means counting ways to fill three positions with digits, so that the result is at most 235.

**Fill the positions from left to right.**

- At the first position, you may write 0, 1 or 2, not more. Otherwise the number would be more than 235.
- If you wrote 0 or 1, the number is already smaller than N, whatever comes next. So the next positions are *free*: any digit from 0 to 9.
- If you wrote 2, you are still matching N exactly. The next position is again limited, this time to 0 through 3.

That "still matching N exactly" condition is the **tight** flag:

| tight | Meaning | This position |
| --- | --- | --- |
| **True** | every digit so far equals N's digit | can go up to N's digit. Choosing exactly that digit keeps you tight. |
| **False** | an earlier digit was smaller than N's | can be anything, and so can all later ones |

**The state for the recursion** is then (position, tight, plus whatever the problem needs to remember about the digits chosen so far).

**Most states are not tight,** and those are where memoization saves the work. "Two positions left, free, with one 1 placed so far" is the same sub-problem, whichever earlier digits led
there.

## The template

Here it is on the problem that counts all the 1s that appear in the numbers from 0 to N. The extra state is how many 1s are already placed:

```python
--8<-- "dsa/worked/l29_3.py:lc233"
```

**Read it as:** "at this position, with this many 1s so far, under this tightness, add up the answers for every digit that I am allowed to put here". When all positions are filled, the number
is finished, and it contributes its count of 1s.

**Cost.** (Number of states) × (digits tried for each state). Here: about 10 positions × 10 possible counts × 2 tight values, times 10 digits. That is a few thousand steps for N up to 10⁹.

**Leading zeros.** Writing 042 as a three-digit string is convenient. But sometimes the zeros in front matter. In "count numbers with all distinct digits", 042 has two zeros only if you count
the leading one, and you should not. So some problems need one more flag, *started*. It says whether a non-zero digit has been written yet. Before that, a 0 is "not really a digit". You will
see it in two of the worked problems.

## The kinds of digit-DP problems

**Count numbers with a digit property.** No repeated digits, only allowed digits, digit sum equal to k. The extra state remembers what the property needs: a bitmask of used digits, or the
running digit sum.

**Count digit occurrences.** The total number of 1s (or 7s) in all numbers up to N. The extra state counts the occurrences so far.

**Ranges.** "Between L and R" is count(R) − count(L − 1). Write a function for "up to N", and call it twice.

**Other bases.** In base 2, the digits are bits, and the same template works on `bin(N)`. Non-negative Integers without Consecutive Ones, below.

## Spotting it in a problem

**Look for** "**count the numbers from 1 to N**" (or in a range), with **N up to 10⁹ or larger**, and a property that only looks at the **digits**.

- If N is small enough to loop over, just loop.
- If the property involves divisibility by a small number, the remainder so far can be part of the state too.

## Worked problems

### LeetCode 233 · Number of Digit One (Hard)

Count the total number of times that the digit 1 appears in all numbers from 0 to n, for n up to about 10⁹.

That is the template above.

The tests compare it with converting every number up to 5,000 to a string, and counting the 1s.

There is also a well-known formula that counts, position by position, how often that position holds a 1. It is shorter, but harder to derive in an interview. The DP carries over to every
other problem here.

### LeetCode 902 · Numbers At Most N Given Digit Set (Hard)

You get a set of digits from 1 to 9 (zero is never in the set). Count the positive integers up to n that can be written using only those digits, each as many times as you like.

**Here, the property is "every digit is in the set".** The tight flag works as before.

**The new part is shorter numbers.** 7 is a valid answer for n = 100 with digits {7}. But it is written as 007, and 0 is not allowed.

**The `started` flag handles this:**

- While nothing has started, *skipping* a position (writing a leading zero) is allowed.
- Skipping makes the number shorter, so it is no longer tight.
- At the end, only numbers that started count, because 000 is not positive.

```python
--8<-- "dsa/worked/l29_3.py:lc902"
```

**Cost.** About 10 positions × 2 × 2 states, each trying up to 9 digits.

The tests compare it with checking every number up to 20,000.

### LeetCode 357 · Count Numbers with Unique Digits (Medium)

Count the numbers x with 0 ≤ x < 10ⁿ whose digits are all different, for n ≤ 8.

**There is no upper limit digit by digit here,** because 10ⁿ − 1 is all 9s. So there is no tight flag.

- The extra state is a bitmask of the digits already used.
- `started` makes sure that leading zeros do not use up the digit 0.

```python
--8<-- "dsa/worked/l29_3.py:lc357"
```

**Cost.** At most 8 positions × 2¹⁰ masks × 2 states, each trying 10 digits.

There is also a simple counting formula (9 × 9 × 8 × ... for each length). It is a good way to check again. The tests compare the DP with checking every number below 10ⁿ, for n up to 5.

### LeetCode 600 · Non-negative Integers without Consecutive Ones (Hard)

Count the integers from 0 to n whose binary form has no two adjacent 1 bits.

The same template, in base 2:

- The extra state is whether the previous bit was a 1.
- Leading zeros do not matter, because a leading 0 can never make two adjacent 1s.

```python
--8<-- "dsa/worked/l29_3.py:lc600"
```

**Cost.** About 30 positions × 2 × 2 states.

The tests compare it with checking `'11' not in bin(x)` for every x up to 5,000.

## Mistakes people make

1. **Getting tight wrong.** The next position is tight only if this one was tight *and* you chose exactly N's digit. A common bug is `tight = (d == top)`. It forgets the "and this one was
   tight" part.
2. **Memoizing on tight positions without including tight in the key.** A tight state and a free state at the same position have different answers. `@cache` on all the parameters handles it
   automatically, as here.
3. **Counting leading zeros as real digits** in problems where it matters (distinct digits, "numbers made of allowed digits"). Use a `started` flag.
4. **Off-by-one at the ends.** Is 0 included? Is N itself included? Write down what count(N) means, and test N = 0, 1, 9, 10.

## Practice

--8<-- "practice-29.3.md"

## Check yourself

??? question "N = 4 7 2. You wrote 4 at the first position. What range of digits is allowed at the second position, and what if you had written 3?"
    After 4 (tight), the second digit can be 0 to 7. After 3 (now free), it can be 0 to 9.

??? question "How do you count numbers between L and R with a property?"
    count(R) − count(L − 1), where count(N) counts from 0 (or 1) to N.

??? question "Why does Number of Digit One run so fast even for n = 10⁹?"
    There are only about 10 positions × 10 counts × 2 tight values of state, each trying 10 digits. So it is a few thousand steps. Memoization means that each state is
    calculated once.

## Follow-ups interviewers ask

??? question "Count numbers up to N whose digit sum is divisible by k."
    Keep (digit sum mod k) in the state, instead of the count. At the end, count the numbers whose remainder is 0.

??? question "Count numbers up to N that are themselves divisible by k."
    Keep (the number so far mod k). Appending digit d changes it to (r × 10 + d) mod k.

??? question "Can you write it without recursion?"
    Yes, as a table over positions from the last to the first. But the recursive form is easier to get right, and it is usually what interviewers expect.

<div class="done-box" data-lesson="29.3"></div>
