# 3.4 Binary numbers and bitwise operators

*Core · about 30 minutes · builds on [3.1](logs-and-powers.md)*

Computers store whole numbers in *binary*, as strings of 0s and 1s. Python lets you work on those *bits* (binary digits) directly, with six operators.

Most problems do not need this. But a few families of problems depend on it:

- listing every subset of a set;
- dynamic programming over subsets;
- some classic bit tricks.

This lesson shows how to read and write small binary numbers, and what each operator does. It also gives the facts that later lessons use.

## Binary is base 2

In decimal, each digit position is worth 10 times the position to its right. In binary, each position is worth **2 times** the position to its right.
From the right, the positions are worth 1, 2, 4, 8, 16, and so on.

So 1101 in binary is 1·8 + 1·4 + 0·2 + 1·1 = 13.

```pycon
>>> 0b1101               # 0b means "binary"
13
>>> bin(13)
'0b1101'
>>> format(13, "08b")    # padded to 8 digits
'00001101'
>>> int("1101", 2)
13
```

A number n has `n.bit_length()` binary digits. For n ≥ 1, that is ⌊log₂ n⌋ + 1. (⌊y⌋ means y rounded down to a whole number.)

## The six bitwise operators

Each operator works on each binary position separately. The last column shows the result for the numbers 12 (1100) and 10 (1010).

| Operator | Name | Rule for each bit | 12 op 10 (1100, 1010) |
| --- | --- | --- | --- |
| `a & b` | AND | 1 if both are 1 | 1000 = 8 |
| <code>a &#124; b</code> | OR | 1 if either is 1 | 1110 = 14 |
| `a ^ b` | XOR | 1 if they differ | 0110 = 6 |
| `~a` | NOT | flips every bit | `~12` is −13 in Python (see below) |
| `a << k` | left shift | moves bits k places left | 12 << 1 = 24 (times 2) |
| `a >> k` | right shift | moves bits k places right | 12 >> 2 = 3 (floor of divide by 4) |

```pycon
>>> 12 & 10, 12 | 10, 12 ^ 10
(8, 14, 6)
>>> 12 << 1, 12 >> 2
(24, 3)
>>> ~12
-13
```

Python integers have no fixed width (no fixed number of bits). So Python does not define `~a` as "flip 32 bits". It defines `~a` as `-a - 1`. When you
need a fixed width, use a *mask* (a number that selects some bits): `~a & 0xFFFFFFFF` keeps only the lowest 32 bits.

## Five everyday moves

Here, `i` is a bit position. Position 0 is the rightmost bit.

| Goal | Code | Example with x = 0b1010 |
| --- | --- | --- |
| Is bit i set? | `(x >> i) & 1` | bit 1 → 1 |
| Set bit i | <code>x &#124; (1 &lt;&lt; i)</code> | bit 0 → 0b1011 |
| Clear bit i | `x & ~(1 << i)` | bit 1 → 0b1000 |
| Flip bit i | `x ^ (1 << i)` | bit 3 → 0b0010 |
| Lowest set bit | `x & -x` | 0b0010 |

```pycon
>>> x = 0b1010
>>> (x >> 1) & 1, bin(x | 1), bin(x & ~(1 << 1)), bin(x ^ (1 << 3)), bin(x & -x)
(1, '0b1011', '0b1000', '0b10', '0b10')
```

## Two facts about XOR

XOR is the most useful operator in interview puzzles, because of two facts:

- A value XOR itself is 0, and a value XOR 0 is the value: `a ^ a == 0` and `a ^ 0 == a`.
- The order does not matter: `a ^ b ^ a == b`.

Now take a list where every value appears twice, except one value. XOR all the values together. Each pair cancels to 0, so only the single value is left.

```pycon
>>> from functools import reduce
>>> reduce(lambda a, b: a ^ b, [4, 1, 2, 1, 2])
4
```

## Sets as bits

A number between 0 and 2ⁿ − 1 can represent a **subset** of n items: bit i is 1 if item i is in the subset, and 0 if it is not. Such a number is often
called a *mask*. If you count from 0 to 2ⁿ − 1, you visit every subset exactly once.

```pycon
>>> items = ["a", "b", "c"]
>>> [[items[i] for i in range(3) if mask >> i & 1] for mask in range(2 ** 3)]
[[], ['a'], ['b'], ['a', 'b'], ['c'], ['a', 'c'], ['b', 'c'], ['a', 'b', 'c']]
```

A warning about the order of operations:

- `mask >> i & 1` works, because Python does `>>` before `&`.
- Python also does `&`, `|` and `^` *before* `==`, `<` and the other comparisons. So in Python, `x & 1 == 0` means `(x & 1) == 0`. But C, C++, Java and
  JavaScript use the opposite order there, so write the brackets anyway: `(x & 1) == 0` is correct in every language, and easier to read.
- The trap that does catch Python programmers is arithmetic: Python does `+` and `-` *before* `<<`. So `1 << n - 1` means `1 << (n − 1)`, not `(1 << n) − 1`.
  To make n one-bits, write `(1 << n) - 1`.

## Check yourself

??? question "What does `x & (x - 1)` do? Try x = 12."
    It clears the lowest set bit (the rightmost 1). 12 = 1100, 11 = 1011, and AND gives 1000 = 8. A loop that repeats this until x is 0 counts the set
    bits.

??? question "How do you test whether x > 0 is a power of two?"
    `(x & (x - 1)) == 0`. A power of two has exactly one set bit, and clearing it leaves 0. In Python, the brackets around `x & (x - 1)` are optional,
    because Python does `&` before `==`. But they are necessary in C and Java, so write them.

```pycon
>>> [x for x in range(1, 20) if (x & (x - 1)) == 0]
[1, 2, 4, 8, 16]
```

<div class="done-box" data-lesson="3.4"></div>
