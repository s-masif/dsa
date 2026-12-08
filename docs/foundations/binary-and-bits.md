# 3.4 Binary numbers and bitwise operators

*Core · about 30 minutes · builds on [3.1](logs-and-powers.md)*

Computers store whole numbers in binary, as strings of 0s and 1s, and Python lets you work on those bits directly with six operators. You
don't need this for most problems, but a few families depend on it: listing every subset of a set, dynamic programming over subsets, and a set of
classic bit tricks. This lesson covers reading and writing small binary numbers and what each operator does, with the facts the later lessons rely on.

## Binary is base 2

In decimal, each digit position is worth 10 times the one to its right. In binary, each position is worth **2
times**. So 1101 in binary is 1·8 + 1·4 + 0·2 + 1·1 = 13.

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

A number n has `n.bit_length()` binary digits, which is ⌊log₂ n⌋ + 1 for n ≥ 1.

## The six bitwise operators

They work on each binary position independently.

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

Python integers have no fixed width, so `~a` is defined as `-a - 1` rather than "flip 32 bits". When you need a
fixed width, mask it: `~a & 0xFFFFFFFF` keeps the lowest 32 bits.

## Five everyday moves

Here `i` is a bit position, counting from 0 at the right.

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

XOR is the most useful operator in interview puzzles:

- `a ^ a == 0` and `a ^ 0 == a`.
- Order doesn't matter: `a ^ b ^ a == b`.

So XOR-ing a list in which every value appears twice except one leaves exactly that one value.

```pycon
>>> from functools import reduce
>>> reduce(lambda a, b: a ^ b, [4, 1, 2, 1, 2])
4
```

## Sets as bits

A number between 0 and 2ⁿ − 1 can represent a **subset** of n items: bit i is 1 if item i is in the subset. Counting
from 0 to 2ⁿ − 1 visits every subset exactly once.

```pycon
>>> items = ["a", "b", "c"]
>>> [[items[i] for i in range(3) if mask >> i & 1] for mask in range(2 ** 3)]
[[], ['a'], ['b'], ['a', 'b'], ['c'], ['a', 'c'], ['b', 'c'], ['a', 'b', 'c']]
```

(`mask >> i & 1` works because `>>` binds more tightly than `&`. But `==`, `<` and the other comparisons bind
*more* tightly than `&`, `|` and `^`, so always write `(x & 1) == 0`, never `x & 1 == 0`.)

## Check yourself

??? question "What does `x & (x - 1)` do? Try x = 12."
    It clears the lowest set bit. 12 = 1100, 11 = 1011, AND gives 1000 = 8. A loop that repeats it until x is 0
    counts the set bits.

??? question "How do you test whether x > 0 is a power of two?"
    `(x & (x - 1)) == 0`: a power of two has exactly one set bit, and clearing it leaves 0. The parentheses
    matter: `==` binds more tightly than `&`.

```pycon
>>> [x for x in range(1, 20) if (x & (x - 1)) == 0]
[1, 2, 4, 8, 16]
```

<div class="done-box" data-lesson="3.4"></div>
