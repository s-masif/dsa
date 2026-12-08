# 3.5 Modular arithmetic

*Core · about 20 minutes · builds on [3.4](binary-and-bits.md)*

The remainder operator `%` does three jobs in algorithm code. It wraps an index around the end of a list, it picks out the digits of a number,
and it keeps enormous answers small, as in problems that say "return the answer modulo 10⁹ + 7". This lesson covers all three, and the rules that let
you take remainders at every step of a calculation instead of only at the end.

## The idea: remainders

`a % m` is the remainder when a is divided by m. For m > 0, Python always returns a value from 0 to m − 1, even for
negative a (some other languages don't):

```pycon
>>> 17 % 5, -3 % 5
(2, 2)
>>> divmod(17, 5)        # quotient and remainder together
(3, 2)
```

Think of a clock: 17 hours after midnight on a 12-hour clock shows 5, because 17 % 12 = 5.

## Use 1: wrap-around indexing

To move around a circular array of length n, use `(i + step) % n`.

```pycon
>>> n = 5
>>> [(4 + step) % n for step in range(4)]
[4, 0, 1, 2]
```

## Use 2: digits of a number

`x % 10` is the last digit and `x // 10` drops it.

```pycon
>>> x, digits = 4071, []
>>> while x > 0:
...     digits.append(x % 10)
...     x //= 10
...
>>> digits
[1, 7, 0, 4]
```

The loop runs once per digit, about log₁₀ x times.

## Use 3: keeping big answers small

Counting problems often ask for the answer "modulo 10⁹ + 7" because the true count is huge. Remainders follow these
rules, so you can take `% MOD` after **every** addition or multiplication instead of only at the end:

\[
(a + b) \bmod m = ((a \bmod m) + (b \bmod m)) \bmod m
\]

\[
(a \cdot b) \bmod m = ((a \bmod m) \cdot (b \bmod m)) \bmod m
\]

```pycon
>>> MOD = 10**9 + 7
>>> a, b = 10**12, 10**15
>>> (a * b) % MOD == ((a % MOD) * (b % MOD)) % MOD
True
```

Python integers never overflow, so in Python taking the remainder early is about **speed** (small numbers are faster)
rather than correctness. In Java or C++ it's also needed to avoid overflow.

Subtraction works too, and Python's `%` already returns a non-negative result: `(a - b) % MOD`. Division does
**not** follow these rules; it needs a modular inverse (lesson 34.1).

## Use 4: even, odd, divisible

`x % 2 == 0` tests evenness (`(x & 1) == 0` does the same with a bit; the parentheses are required). `x % k == 0` tests divisibility by k.

## Check yourself

??? question "In Python, what's `-7 % 3`? Why might another language disagree?"
    2, because Python's result takes the sign of the divisor, so it's always in 0..m − 1 for m > 0. C, C++ and Java
    return −1 for `-7 % 3`, because their remainder takes the sign of the dividend.

??? question "You add up a million numbers, each below 10⁹, and must return the sum modulo 10⁹ + 7. When should you apply `%`?"
    Anywhere is correct in Python. Applying it after each addition keeps every intermediate value small; applying
    it once at the end gives the same result.

<div class="done-box" data-lesson="3.5"></div>
