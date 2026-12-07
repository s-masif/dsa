# 34.1 Number theory and randomness

*Extended · about 40 minutes · builds on [3.5](../foundations/modular-arithmetic.md), [12.2](../core/bounds.md)*

**You already know** modular arithmetic and binary search on prefix sums.

**After this lesson you'll be able to** compute gcds, powers modulo m, primes up to n and modular inverses, and write the
two random-sampling algorithms interviews ask about.

## Greatest common divisor (Euclid)

gcd(a, b) = gcd(b, a mod b), because any common divisor of a and b also divides a mod b. The numbers shrink at least
by half every two steps: O(log min(a, b)).

```python
--8<-- "dsa/u30_extended.py:gcd"
```

`math.gcd` and `math.lcm` are built in; lcm(a, b) = a · b / gcd(a, b).

## Fast power modulo m

Square the base and halve the exponent (lesson 14.1's idea, as a loop over the exponent's bits):

```python
--8<-- "dsa/u30_extended.py:fast-pow"
```

Python's `pow(base, exp, mod)` does the same thing, and it's what you'd use in real code.

**Modular inverse.** Division doesn't work with remainders, but dividing by a is the same as multiplying by a number
a⁻¹ with a · a⁻¹ ≡ 1 (mod m). For a prime modulus p (such as 10⁹ + 7) and a not divisible by p, Fermat's little
theorem gives a⁻¹ = a^(p−2) mod p. Python 3.8+ also accepts `pow(a, -1, m)`. This is how counting problems compute
n choose k modulo a prime.

```pycon
>>> p = 10**9 + 7
>>> inv3 = pow(3, -1, p)
>>> 3 * inv3 % p
1
>>> pow(3, p - 2, p) == inv3
True
```

## Sieve of Eratosthenes

Cross out multiples of each prime, starting from its square (smaller multiples were crossed out by smaller primes):

```python
--8<-- "dsa/u30_extended.py:sieve"
```

**O(n log log n)** time, O(n) space.

## Reservoir sampling: one item from a stream of unknown length

Keep the i-th item with probability 1/i. By induction, after n items every item has been kept with probability 1/n:
item i survives every later step j with probability (j − 1)/j, and the product telescopes.

```python
--8<-- "dsa/u30_extended.py:reservoir"
```

## Picking by weight

Pick index i with probability proportional to `weights[i]`: lay the weights end to end (prefix sums), choose a random
point, and binary-search which segment it falls in.

```python
--8<-- "dsa/u30_extended.py:weighted"
```

We checked both samplers' frequencies over tens of thousands of draws, and the number-theory functions against
Python's built-ins.

## Practice

--8<-- "practice-34.1.md"

<div class="done-box" data-lesson="34.1"></div>
