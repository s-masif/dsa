# 30.1 Bit manipulation patterns

*Extended · about 30 minutes · builds on [3.4](../foundations/binary-and-bits.md)*

**You already know** binary numbers, the six bitwise operators and the XOR facts.

**After this lesson you'll be able to** use the handful of bit patterns that appear in interviews, and handle Python's
unlimited-size integers when a problem assumes 32-bit numbers.

## Counting set bits

`x & (x - 1)` clears the lowest set bit, so a loop counts the 1s in as many steps as there are 1s:

```python
--8<-- "dsa/u30_extended.py:popcount"
```

In real code, `bin(x).count("1")` or (Python 3.10+) `x.bit_count()` does the same.

For **every** number from 0 to n, reuse earlier answers: i has the bits of `i >> 1` plus its own last bit, a tiny DP.

```python
--8<-- "dsa/u30_extended.py:counting-bits"
```

## XOR cancels pairs

`a ^ a = 0` and order doesn't matter, so XOR-ing everything leaves only what's unpaired. Finding the missing number
in 0..n: XOR every index with every value, and the present values cancel their indices.

```python
--8<-- "dsa/u30_extended.py:missing"
```

## Python integers aren't 32-bit

Python integers grow without limit and negative numbers behave as if they had infinitely many leading 1s. Problems
written for Java or C++ (reverse bits, add without +) assume 32-bit two's complement. Mask with `0xFFFFFFFF` to keep 32
bits, and convert the result back to a signed number at the end:

```python
--8<-- "dsa/u30_extended.py:add-32"
```

`a ^ b` adds without carries and `(a & b) << 1` are the carries; repeat until no carries remain. We compared it
with real 32-bit wrap-around on random signed values.

## Masks as sets

A number with n bits can stand for a subset of n items (lesson 3.4). That's the basis of bitmask DP (lesson 29.1) and
of BFS over (position, visited set) states.

## Practice

--8<-- "practice-30.1.md"

<div class="done-box" data-lesson="30.1"></div>
