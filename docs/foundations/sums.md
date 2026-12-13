# 3.2 Sums that appear in loops

*Core · about 25 minutes · builds on [2.1](counting-steps.md)*

Sometimes an inner loop runs a different number of times on each pass of the outer loop. Then the total work is a sum: 1 + 2 + 3 + …, or
1 + 2 + 4 + 8 + …, or something similar.

Three sums cover almost every loop that you will analyse in this handbook. For each one, this lesson shows:

- why it is true, with a picture instead of a formula to memorise;
- the kind of code that produces it.

## Sum 1: 1 + 2 + … + n = n(n + 1)/2

Write the sum forwards. Under it, write the same sum backwards. Then add the two rows column by column:

```text
  1   +   2   + ... + (n-1) +   n
  n   + (n-1) + ... +   2   +   1
-------------------------------------
(n+1) + (n+1) + ... + (n+1) + (n+1)     <- n columns
```

Every column adds up to n + 1, and there are n columns. So the two rows together make n(n + 1), and one row is **n(n + 1)/2**. This is Θ(n²).

If you shift the sum by one, you get 0 + 1 + … + (n − 1) = n(n − 1)/2. This is the "every pair i < j" count from lesson 2.1.

```pycon
>>> n = 100
>>> sum(range(1, n + 1)), n * (n + 1) // 2
(5050, 5050)
```

## Sum 2: 1 + 2 + 4 + … + 2ᵏ = 2^(k+1) − 1

Each term is bigger than all the earlier terms added together. Check the small cases:

- 1 = 2 − 1
- 1 + 2 = 4 − 1
- 1 + 2 + 4 = 8 − 1

Why the pattern always continues: suppose the sum up to 2ᵏ is 2^(k+1) − 1. Add the next power, 2^(k+1). You get 2^(k+1) − 1 + 2^(k+1) = 2^(k+2) − 1,
which is the same pattern one step further. So the pattern never stops. (Lesson 3.3 calls this kind of argument *induction*.)

The result: **a doubling sum is less than twice its last term.** If the last term is at most n, the whole sum is less than 2n. That is why doubling arrays
have O(1) amortized appends (lesson 2.3).

The same is true for halving: n + n/2 + n/4 + … < 2n.

```pycon
>>> k = 10
>>> sum(2 ** i for i in range(k + 1)), 2 ** (k + 1) - 1
(2047, 2047)
```

## Sum 3: 1 + 1/2 + 1/3 + … + 1/n ≈ ln n

This sum is called the *harmonic* sum. It grows like the natural logarithm, ln n, so it is Θ(log n).

It appears when a loop does n/1 + n/2 + n/3 + … + n/n work. An example is a loop that visits every multiple of every number up to n. That is n × (1 + 1/2 + …
+ 1/n), so the total is about n ln n, which is Θ(n log n).

```pycon
>>> import math
>>> n = 1_000_000
>>> round(sum(1 / i for i in range(1, n + 1)), 3), round(math.log(n), 3)
(14.393, 13.816)
```

The difference between the two values gets closer and closer to a constant (about 0.577). So the growth is logarithmic.

## Reading a loop as a sum

| Loop | Sum | Total |
| --- | --- | --- |
| `for i in range(n): for j in range(i): ...` | 0 + 1 + … + (n − 1) | n(n − 1)/2, Θ(n²) |
| `size = 1; while size <= n: (size steps); size *= 2` | 1 + 2 + 4 + … | under 2n, Θ(n) |
| `for d in range(1, n+1): for m in range(d, n+1, d): ...` | n/1 + n/2 + … + n/n | about n ln n, Θ(n log n) |

## Check yourself

??? question "What's 2 + 4 + 6 + … + 2n?"
    2(1 + 2 + … + n) = n(n + 1).

??? question "A loop does n, then n/2, then n/4, … steps until it reaches 1. What's the total, in O-notation?"
    Less than 2n, so O(n).

<div class="done-box" data-lesson="3.2"></div>
