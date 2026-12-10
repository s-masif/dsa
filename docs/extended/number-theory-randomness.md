# 34.1 Number theory and randomness

*Extended · about 60 minutes · builds on [3.5](../foundations/modular-arithmetic.md), [12.2](../core/bounds.md), [14.1](../recursion/recursion.md)*

A handful of mathematical tools turn up in coding interviews often enough to deserve a lesson: the greatest common divisor, powers taken
modulo a number, finding all the primes up to n, and dividing when you're working with remainders. Alongside them sit two small
algorithms about randomness that interviewers love because they're short, clever and easy to get subtly wrong: choosing one item fairly
from a stream whose length you don't know, and choosing an item with probability proportional to its weight.

None of this needs much mathematics beyond lesson 3.5. What it needs is care with one or two arguments, especially the proof that the
random algorithms really are fair, which this lesson works through.

## Greatest common divisor (Euclid)

The greatest common divisor of a and b equals the greatest common divisor of b and `a mod b`, because any number that divides both a and b
also divides their difference, and so divides `a mod b` too, and the other way round. Repeating that step shrinks the numbers quickly: the
larger one at least halves every two steps, so Euclid's algorithm takes O(log min(a, b)) steps.

```python
--8<-- "dsa/u30_extended.py:gcd"
```

In real code, `math.gcd` and `math.lcm` are built in. The least common multiple is a × b / gcd(a, b).

## Fast power modulo m

To compute a large power modulo m, square the base and halve the exponent, the idea from lesson 14.1, written as a loop over the bits of the
exponent. Reducing modulo m after every multiplication keeps the numbers small.

```python
--8<-- "dsa/u30_extended.py:fast-pow"
```

Python's `pow(base, exp, mod)` does exactly this, and it's what you'd use in practice.

### Dividing with remainders: the modular inverse

Division doesn't work directly with remainders, but dividing by a is the same as multiplying by a number written a⁻¹, with a × a⁻¹ ≡ 1 (mod m).
When the modulus is a prime p, such as 10⁹ + 7, and a isn't a multiple of p, Fermat's little theorem gives a⁻¹ = a^(p−2) mod p. From Python 3.8,
`pow(a, -1, m)` computes the inverse directly. This is how counting problems compute "n choose k" modulo a prime: multiply factorials and inverses
of factorials.

```pycon
>>> p = 10**9 + 7
>>> inv3 = pow(3, -1, p)
>>> 3 * inv3 % p
1
>>> pow(3, p - 2, p) == inv3
True
```

## Sieve of Eratosthenes

To find every prime up to n, write down all the numbers and cross out the multiples of each prime in turn. Start crossing out from the prime's
*square*: smaller multiples of p have a smaller prime factor and were already crossed out. And stop once p × p is larger than n, because any
composite number up to n has a prime factor at most √n.

```python
--8<-- "dsa/u30_extended.py:sieve"
```

The work adds up to **O(n log log n)**, which in practice is barely more than O(n), and O(n) memory.

## Reservoir sampling: one item from a stream of unknown length

You're shown items one at a time and don't know how many will come. At the end you must return one of them, chosen uniformly at random, using
O(1) memory. The trick: when the i-th item arrives, keep it (replacing whatever you had) with probability 1/i.

```python
--8<-- "dsa/u30_extended.py:reservoir"
```

Why is that fair? Suppose n items arrive. Item i is chosen when it arrives with probability 1/i, and then it must survive every later step j,
where it's replaced with probability 1/j, so it survives with probability (j − 1)/j. Multiply those together:

\[
\frac{1}{i} \cdot \frac{i}{i+1} \cdot \frac{i+1}{i+2} \cdots \frac{n-1}{n} = \frac{1}{n}.
\]

Every factor cancels with the next, leaving 1/n for every item. The same idea extended to keeping k items gives a uniform sample of size k.

## Picking by weight

To pick position i with probability `weights[i] / total`, lay the weights end to end on a line, as prefix sums. Choose a random point on the line,
and find which segment it lands in, with binary search (lesson 12.2). Heavier items have longer segments, so they're hit more often, in exact
proportion.

```python
--8<-- "dsa/u30_extended.py:weighted"
```

Building costs O(n), and each pick O(log n). The tests check both samplers' frequencies over tens of thousands of draws, and the number theory
functions against Python's built-ins and TheAlgorithms' sieve.

## The kinds of problems

**Divisibility.** Greatest common divisors, least common multiples, reducing fractions, whether a pattern repeats with some period. Euclid.

**Huge numbers modulo m.** Answers "modulo 10⁹ + 7", large powers, combinations. Fast power and modular inverses.

**Primes.** Counting or listing primes up to n, factorising many numbers. The sieve, sometimes storing each number's smallest prime factor.

**Random choices.** Uniform choice from a stream (reservoir sampling), weighted choice (prefix sums and binary search), shuffling (Fisher–Yates: for each
position from the end, swap it with a random earlier or equal position).

## Spotting it in a problem

"**Modulo 10⁹ + 7**", "**greatest common divisor**", "**primes less than n**", "**a to the power b**" with huge b, and, for randomness, "**uniformly at
random**", "**probability proportional to**", "**the length is unknown**" or "**too large to fit in memory**".

## Worked problems

### LeetCode 1979 · Find Greatest Common Divisor of Array (Easy)

Return the greatest common divisor of the smallest and largest numbers in `nums`. One pass for the minimum and maximum, then Euclid: O(n + log max). The tests
compare it with `math.gcd`.

### LeetCode 204 · Count Primes (Medium)

Return the number of primes strictly less than n, for n up to 5 × 10⁶. Checking each number by trial division would be far too slow; the sieve is the intended
solution. The only trap is "strictly less than", which is why our wrapper sieves up to n − 1.

```python
--8<-- "dsa/worked/l34_1.py:lc204"
```

O(n log log n) time and O(n) memory. The tests compare it with trial division for n up to 300.

### LeetCode 372 · Super Pow (Medium)

Compute a^b mod 1337, where b is a huge number given as a list of its decimal digits.

The digits arrive from the most significant end, so build the power as you read them. If the digits read so far form the number x, and the next digit is d, the
new number is 10x + d, and a^(10x + d) = (a^x)^10 × a^d. So keep `result = a^x mod 1337`, and for each new digit replace it with `result^10 × a^d`, reducing modulo
1337 at every step.

```python
--8<-- "dsa/worked/l34_1.py:lc372"
```

Each digit costs two small fast powers, so the time is O(len(b)). Python could compute `int("".join(...))` and call `pow` directly, which is what the tests do, but
in languages without big integers, and as a demonstration of the exponent rule, the digit-by-digit version is the point of the problem.

### LeetCode 528 · Random Pick with Weight (Medium)

Design a class that receives positive weights `w` and has a method `pickIndex()`, which returns index i with probability `w[i] / sum(w)`.

This is the weighted picker above: prefix sums in the constructor, and a random point plus binary search in each pick.

```python
--8<-- "dsa/worked/l34_1.py:lc528"
```

O(n) to build and O(log n) per pick. Since the answers are random, our tests can't compare with the problem's printed examples; instead, they draw 20,000 picks with
a fixed seed and check that each index's frequency is within 0.02 of its expected probability.

### LeetCode 382 · Linked List Random Node (Medium)

Given a linked list, return a random node's value, each node equally likely. The follow-up asks what to do if the list is extremely long and its length is unknown.

You could copy the values into a Python list and pick a random position, O(n) memory. The follow-up points to reservoir sampling: walk the list, keeping the k-th node
with probability 1/k, which needs O(1) memory and never needs to know the length.

```python
--8<-- "dsa/worked/l34_1.py:lc382"
```

Each call is O(n). The tests check, over 20,000 calls, that every value comes up with a frequency close to its share of the list.

### LeetCode 398 · Random Pick Index (Medium)

Given `nums`, which may contain repeats, design `pick(target)`, which returns a random position where `nums` equals `target`, each such position equally likely.

This is reservoir sampling over a filtered stream: walk the list, and among the positions holding `target`, keep the k-th one with probability 1/k.

```python
--8<-- "dsa/worked/l34_1.py:lc398"
```

O(n) per pick and O(1) extra memory. The alternative, a dictionary from each value to its list of positions, makes each pick O(1) at the cost of O(n) memory, which is
usually the better trade if `pick` is called often. The tests check the frequency of every position over 20,000 picks.

## Mistakes people make

Forgetting to reduce modulo m after each multiplication lets numbers grow huge (slow in Python, overflowing elsewhere). Using `a^(p−2)` as an inverse when p isn't prime,
or when a is a multiple of p, gives wrong results. Starting the sieve's crossing out at 2p instead of p² is correct but slower, while stopping the outer loop too early
leaves composites. In reservoir sampling, keeping the new item with probability 1/(i + 1) or k/i, mixing up the count, makes the sample unfair. And in weighted picking,
choosing a random point in [1, total] while using the wrong bisect function shifts every segment by one.

## Practice

--8<-- "practice-34.1.md"

## Check yourself

??? question "Why does the sieve start crossing out multiples of p at p × p?"
    Any smaller multiple k × p with k < p has a prime factor smaller than p, so it was crossed out already.

??? question "In reservoir sampling, what's the probability that the third of five items is the one returned?"
    1/3 × 3/4 × 4/5 = 1/5.

??? question "How do you divide by 3 modulo the prime 10⁹ + 7?"
    Multiply by the inverse of 3, which is `pow(3, 10**9 + 5, 10**9 + 7)`, or `pow(3, -1, 10**9 + 7)` in Python 3.8+.

## Follow-ups interviewers ask

??? question "Count Primes for n = 10⁹?"
    A full sieve needs 10⁹ entries, too much memory. A segmented sieve processes the range in blocks, using only the primes up to √n.

??? question "How do you pick a random item from a stream of unknown length?"
    Reservoir sampling: keep the i-th item with probability 1/i, replacing the current choice. Each item ends up chosen with probability 1/n.

??? question "Random Pick with Weight if the weights change?"
    Store the weights in a Fenwick tree, so both updating a weight and finding the item for a random number take O(log n).
<div class="done-box" data-lesson="34.1"></div>
