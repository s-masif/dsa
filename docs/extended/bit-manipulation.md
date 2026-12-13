# 30.1 Bit manipulation patterns

*Extended · about 50 minutes · builds on [3.4](../foundations/binary-and-bits.md)*

Lesson 3.4 introduced binary numbers and the six bitwise operators. This lesson is about using them.

A small set of bit methods comes up again and again in interviews:

- counting the 1 bits;
- finding the one number without a partner;
- reversing the bits of a number;
- adding without the `+` operator.

Each method depends on a single fact about how bits behave. When you know the fact, the code is a few lines.

There is also one trap specific to Python, and this lesson takes it seriously. Python's integers have no fixed size, but many bit problems are written with 32-bit integers in mind.
Knowing how to act like a 32-bit machine in Python saves a lot of confusion.

## Counting set bits

**`x & (x − 1)` clears the lowest 1 bit of x.** Here is why:

1. Subtracting 1 changes the lowest 1 into 0, and every 0 below it into 1.
2. ANDing with the original then removes all of those.

So a loop that keeps doing it counts the 1s, in as many steps as there are 1s:

```python
--8<-- "dsa/u30_extended.py:popcount"
```

In everyday code, `bin(x).count("1")` or, from Python 3.10, `x.bit_count()` does the same.

**To count the bits of *every* number from 0 to n, use earlier answers again.** The number i has the same bits as i >> 1 (i with its last bit dropped), plus its own last bit, i & 1. That is a
tiny dynamic programming recurrence:

```python
--8<-- "dsa/u30_extended.py:counting-bits"
```

## XOR cancels pairs

Two facts about XOR do a lot of work:

- a ^ a = 0;
- the order of XORs does not matter.

So XOR-ing a whole list together cancels every value that appears an even number of times, and leaves what is unpaired.

**To find the missing number in 0..n,** XOR every index with every value. Each value that is present cancels its own index. Only the missing one survives.

```python
--8<-- "dsa/u30_extended.py:missing"
```

## Python integers aren't 32-bit

Python integers grow without limit. Negative numbers behave as if they had infinitely many leading 1s.

Problems written for Java or C++, such as "reverse the bits" or "add two numbers without using +", assume 32-bit two's complement, where values wrap around. To act like that in Python:

1. Mask with `0xFFFFFFFF` to keep only the lowest 32 bits.
2. At the end, change the result back into a signed number if its top bit is set.

```python
--8<-- "dsa/u30_extended.py:add-32"
```

**The addition itself uses a neat pair of facts:**

- `a ^ b` adds the bits without carrying;
- `(a & b) << 1` is exactly the carries.

Repeat until there are no carries left.

The tests compare it with real 32-bit wrap-around, on random signed values.

## The kinds of bit problems

**Counting and testing bits.** How many 1s; is this a power of two (`x > 0 and (x & (x − 1)) == 0`); what is the lowest set bit (`x & −x`).

**Cancelling with XOR.** The single number among pairs; the missing number; the two numbers that appear once among pairs (split them by a bit where they differ).

**Counting bit by bit.** When values appear three times instead of twice, XOR no longer cancels. But you can count, for each bit position, how many numbers have it, and take the count modulo 3.
Single Number II, below.

**Moving bits around.** Reversing bits, swapping odd and even bits, shifting with wrap-around. Build the result one bit at a time, with shifts.

**Masks as sets.** A number with n bits can stand for a subset of n items (lesson 3.4). That is the base of bitmask DP, and of BFS over (position, visited set) states in lesson 29.1.

## Spotting it in a problem

**The problem usually mentions** **bits**, **binary**, **XOR**, or **32-bit integers**. Or it asks for something with **O(1) extra memory** where a hash map would otherwise be obvious (finding the
unpaired value).

Also watch for "**without using + or −**" and "**power of two**".

## Worked problems

### LeetCode 191, 338, 268 and 371 · the patterns above

| Problem | Code |
| --- | --- |
| Number of 1 Bits (191), Counting Bits (338) | the counting functions |
| Missing Number (268) | the XOR method |
| Sum of Two Integers (371) | the 32-bit addition |

The tests compare each with a direct calculation: `bin(x).count("1")`, set difference, and Python's own addition wrapped to 32 bits.

### LeetCode 136 · Single Number (Easy)

Every number in the list appears twice, except one, which appears once. Find it, in O(n) time and O(1) extra memory.

A dictionary of counts would work, but it uses O(n) memory.

**XOR does it with one variable.** XOR everything together. Each pair cancels to 0, which leaves the single number. The order does not matter, so the pairs do not need to be next to each other.

```python
--8<-- "dsa/worked/l30_1.py:lc136"
```

**Cost.** O(n) time and O(1) memory.

**Negative numbers work too,** because XOR works on Python's integers bit by bit, however many bits they have.

The tests compare it with counting.

### LeetCode 190 · Reverse Bits (Easy)

Reverse the bits of a 32-bit unsigned integer. For example, `00000010100101000001111010011100` becomes `00111001011110000010100101000000`.

**Build the answer one bit at a time:**

1. Take n's lowest bit with `n & 1`.
2. Append it to the answer: shift the answer left, and OR the bit in.
3. Drop that bit from n with `n >>= 1`.

**Doing it exactly 32 times is important.** The leading zeros of n become trailing zeros of the answer. A loop that stopped when n became 0 would lose them.

```python
--8<-- "dsa/worked/l30_1.py:lc190"
```

**Cost.** 32 steps, so O(1).

If the function is called many times, you can make it faster by reversing a byte at a time, with a table of 256 answers calculated in advance. That is LeetCode's follow-up.

The tests compare it with formatting the number as a 32-character binary string, and reversing that.

### LeetCode 137 · Single Number II (Medium)

Every number appears three times, except one, which appears once. Find it in O(n) time and O(1) extra memory.

**XOR no longer works,** because three copies of a value XOR to the value itself.

**Count instead, one bit position at a time:**

1. For each of the 32 positions, count how many numbers have that bit set.
2. The numbers that appear three times add a multiple of 3 to every count. So the count modulo 3 is exactly the single number's bit.
3. Put those bits together, and you have the number.

```python
--8<-- "dsa/worked/l30_1.py:lc137"
```

**Cost.** 32 passes over the list: O(32n), which is O(n), with O(1) memory.

**The last line treats bit 31 as a sign bit,** the way a 32-bit integer would. So negative answers come out negative in Python.

A more clever solution keeps two variables, `ones` and `twos`, that track the count modulo 3 for all bits at once. It is worth looking up when you understand this version.

The tests compare it with counting, on lists with negative numbers.

### LeetCode 7 · Reverse Integer (Medium)

Reverse the digits of a signed 32-bit integer. If the reversed value is outside the 32-bit range, return 0. The statement adds that you should assume that the machine cannot store 64-bit
integers.

**In Python, you *could* reverse the string, convert it, and compare with the limits afterwards,** because Python's integers do not overflow. That answers the question, but it ignores the 64-bit
rule, which is the whole point of the problem.

**The interview answer** builds the result one digit at a time. *Before* each step, it checks that result × 10 + digit cannot be more than the limit. Rearranged so that nothing large is ever
calculated, the condition is result ≤ (limit − digit) // 10.

```python
--8<-- "dsa/worked/l30_1.py:lc7"
```

**Cost.** At most 10 digits: O(1).

**Both signs with one check.** Work with the absolute value, and a limit chosen by sign: 2³¹ − 1 for positive results, and 2³¹ for negative ones.

The tests compare it with a digit-by-digit reversal checked against the range at the end, on random values, and on values just inside and just outside the limit.

## Mistakes people make

1. **Operator precedence.** Python does `+` and `-` before `<<`, so `1 << n - 1` means `1 << (n − 1)`, not `(1 << n) − 1`. (Python does `&` before `==`, so
   `x & 1 == 0` works in Python, but not in C or Java. Write `(x & 1) == 0` anyway; it is correct everywhere.)
2. **Forgetting Python's unlimited integers.** "32-bit" loops run forever on negative numbers. Mask with `0xFFFFFFFF`.
3. **Stopping a bit loop when the number becomes 0.** It drops leading zeros in problems like Reverse Bits.
4. **Forgetting to change a 32-bit result back to a signed number.** It returns huge positive numbers where negatives were expected.

## Practice

--8<-- "practice-30.1.md"

## Check yourself

??? question "What does `x & (x − 1)` do, and how does it test for a power of two?"
    It clears the lowest set bit. A positive x is a power of two exactly when it has one set bit. So then `x & (x − 1)` is 0.

??? question "Why does XOR-ing the whole list find the single number?"
    Each pair cancels to 0, because a ^ a = 0. The order of XORs does not matter. And x ^ 0 = x. So only the unpaired value remains.

??? question "Why does Single Number II take each bit count modulo 3?"
    The numbers that appear three times add a multiple of 3 to every bit count. So what is left over is the single number's bit.

## Follow-ups interviewers ask

??? question "Count the set bits of every number from 0 to n in O(n)."
    bits[i] = bits[i >> 1] + (i & 1): dropping the last bit gives a smaller number that is already calculated. Or bits[i] = bits[i & (i − 1)] + 1.

??? question "How do you check whether a number is a power of two?"
    n > 0 and (n & (n − 1)) == 0. A power of two has exactly one set bit, and n − 1 flips it and everything below it.

??? question "Single Number when every other value appears three times?"
    Count each bit position over all numbers, modulo 3. The bits left over form the single number. Watch the sign bit in Python, which has no fixed width.
<div class="done-box" data-lesson="30.1"></div>
