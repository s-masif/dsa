# 3.5 Modular arithmetic

*Core · about 20 minutes · builds on [3.4](binary-and-bits.md)*

The remainder operator `%` does three jobs in algorithm code:

1. It moves an index from the end of a list back to the start ("wrap-around").
2. It gets the digits of a number.
3. It keeps very large answers small, as in problems that say "return the answer modulo 10⁹ + 7".

This lesson covers all three. It also gives the rules that let you take remainders at every step of a calculation, not only at the end.

## The idea: remainders

`a % m` is the remainder when you divide a by m. For m > 0, Python always returns a value from 0 to m − 1, even when a is negative. (Some other
languages do not.)

```pycon
>>> 17 % 5, -3 % 5
(2, 2)
>>> divmod(17, 5)        # quotient and remainder together
(3, 2)
```

Think of a clock. On a 12-hour clock, 17 hours after midnight shows 5, because 17 % 12 = 5.

## Use 1: wrap-around indexing

In a *circular* array of length n, the item after the last item is the first item again. To move around it, use `(i + step) % n`.

```pycon
>>> n = 5
>>> [(4 + step) % n for step in range(4)]
[4, 0, 1, 2]
```

## Use 2: digits of a number

`x % 10` is the last digit of x, and `x // 10` removes that digit. Repeat both until x is 0:

```pycon
>>> x, digits = 4071, []
>>> while x > 0:
...     digits.append(x % 10)
...     x //= 10
...
>>> digits
[1, 7, 0, 4]
```

The loop runs once for each digit, so it runs about log₁₀ x times.

## Use 3: keeping big answers small

Counting problems often ask for the answer "modulo 10⁹ + 7", because the true count is very large. Remainders obey the rules below. Because of them,
you can take `% MOD` after **every** addition or multiplication, not only at the end, and still get the same result:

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

Why take the remainder early?

- In Python, integers never overflow. So taking the remainder early is about **speed**: small numbers are faster to work with. It is not needed for
  correctness.
- In Java or C++, numbers have a fixed size. There, taking the remainder early is also necessary to avoid overflow.

Subtraction also works: `(a - b) % MOD`. Python's `%` already returns a result that is not negative.

Division does **not** obey these rules. It needs a *modular inverse* (lesson 34.1).

## Use 4: even, odd, divisible

- `x % 2 == 0` tests whether x is even. `(x & 1) == 0` does the same with a bit (lesson 3.4). The parentheses are necessary.
- `x % k == 0` tests whether x is divisible by k.

## Check yourself

??? question "In Python, what's `-7 % 3`? Why might another language disagree?"
    2. Python's result has the same sign as the divisor, so it is always in 0..m − 1 for m > 0. C, C++ and Java return −1 for `-7 % 3`, because their
    remainder has the same sign as the dividend (the number that is divided).

??? question "You add up a million numbers, each below 10⁹, and must return the sum modulo 10⁹ + 7. When should you apply `%`?"
    In Python, both places are correct. If you apply it after each addition, every value on the way stays small. If you apply it once at the end, you get
    the same result.

<div class="done-box" data-lesson="3.5"></div>
