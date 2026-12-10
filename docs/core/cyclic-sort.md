# 6.3 Index as a hash: cyclic sort

*Core · about 50 minutes · builds on [4.1](arrays.md), [5.1](hash-maps.md), [6.2](two-pointers-same-direction.md)*

Some problems hand you a list of length n whose values are all in the range 1 to n, or nearly so, and ask what's missing,
what's repeated, or what's out of place. A set answers all of these in O(n) time, but it uses O(n) extra memory, and
interviewers often follow up with "can you do it without the extra memory?" The trick that answers yes is to notice that
the list itself already has n seats, numbered 0 to n − 1, and that each value v has a natural seat: index v − 1. If you
move every value into its own seat, then any seat whose value is wrong tells you something, and you never needed a second
structure. That idea is called *cyclic sort*, or more generally *using the index as a hash*.

This lesson shows the sorting version and a second version that marks seats with a minus sign instead of moving values.
Both are short, but both have a subtle detail that trips people up, and this lesson points at each one.

## The idea: every value has a seat

Picture a cinema with n seats, numbered 1 to n, and n people holding tickets with seat numbers on them. Some tickets are
duplicates, so some seats will stay empty. Walk along the row. If the person in front of you is in the wrong seat, send them
to the seat on their ticket, and whoever was sitting there comes back to you instead. Keep doing that until the person in
front of you is either in the right seat or holds a ticket for a seat that's already correctly filled (a duplicate). Then move
on to the next seat.

In code, "seat k" is index k − 1:

```python
--8<-- "dsa/worked/l06_3.py:cyclic-sort"
```

Step through it on [3, 4, −1, 1], the first example of First Missing Positive below:

<div class="stepper" data-trace="cyclic-sort"></div>

After this runs, every value v from 1 to n that occurs in the list sits at index v − 1. The seats left over hold the
duplicates, and values outside 1..n (zeros, negatives, very large numbers), which were skipped because they have no seat.

**Why it's O(n) even with the inner loop.** The `while` loop can run many times for one i, which makes it look quadratic.
But every swap puts at least one value into its correct seat for good, and a value in its correct seat is never moved again.
So there are at most n swaps in total, across the whole run, plus n checks that fail. That's O(n) time and O(1) extra memory.

**Why the loop can't run forever.** The condition `nums[nums[i] - 1] != nums[i]` stops the loop when the target seat
already holds the same value. Without that check, two copies of the same value would swap with each other forever.

## The second way: mark the seat with a sign

Sometimes you're not allowed to reorder the list, or you only need to know *whether* each value has been seen. Then, instead
of moving values, you can leave a mark in the seat. If the values are all positive, a minus sign is a free bit of storage:
make `nums[v - 1]` negative to record "v has been seen". When you later read a value that may already be marked, use its
absolute value.

The two versions answer the same kind of question. The sign version is often shorter; the swap version also handles values
outside 1..n gracefully, which matters for First Missing Positive below. Both change the input list, which is worth saying
out loud in an interview. If the caller needs it unchanged, you can undo the signs at the end with one more pass.

## The kinds of index-as-a-hash problems

**What's missing?** Place every value, then any seat k whose value isn't k + 1 belongs to a missing number. Find All Numbers
Disappeared in an Array below, and Missing Number (268), which lesson 30.1 also solves with XOR.

**What's repeated?** After placing, the values sitting in wrong seats are the extra copies. Or, with signs, a seat that is
already negative when you try to mark it means you've seen the value before. Find All Duplicates in an Array and Set Mismatch
below. Find the Duplicate Number (287), solved in lesson 11.2 with fast and slow pointers, belongs here too, but it forbids
changing the list, so the index trick isn't allowed there.

**The smallest positive integer that's absent.** Only values 1..n can matter (n numbers can't fill more than n seats), so
everything else is ignored. First Missing Positive below.

## Spotting it in a problem

Three clues together point at this lesson:

- the values are bounded by the length, as in "integers in the range [1, n]" or "0 to n";
- the question is about missing, duplicate or misplaced values;
- the follow-up asks for O(1) extra memory, or O(n) time without sorting.

If the values aren't tied to the length (say, up to 10⁹ in a list of 1,000), there's no seat for each value, and a set or
sorting is the right tool instead.

## Worked problems

### LeetCode 448 · Find All Numbers Disappeared in an Array (Easy)

A list of n numbers, each between 1 and n; some appear twice and some not at all. Return the numbers from 1 to n that don't
appear.

This is the plain version. Seat everyone, then walk the seats: a seat whose occupant is wrong is a seat whose owner never
came.

```python
--8<-- "dsa/worked/l06_3.py:lc448"
```

O(n) time, and no extra memory apart from the answer. (LeetCode's follow-up says the returned list doesn't count.) The tests
replay the statement's examples and compare with a set-based answer on random lists.

### LeetCode 645 · Set Mismatch (Easy)

The list should be 1 to n, but one number was overwritten by a copy of another. Return the duplicated number and the missing one,
in that order.

After seating everyone, exactly one seat is wrong. Its owner, k + 1, is the missing number, and the value sitting in it is
the extra copy: it couldn't go to its own seat because its twin was already there.

```python
--8<-- "dsa/worked/l06_3.py:lc645"
```

O(n) time and O(1) memory. There are also neat answers using sums or XOR, which lesson 30.1's ideas lead to, but this one
explains itself. The tests compare it with counting on random lists made by overwriting one value.

### LeetCode 442 · Find All Duplicates in an Array (Medium)

A list of n numbers in 1..n where each appears once or twice. Return every number that appears twice, using O(n) time and only
constant extra memory.

This time the sign version is the natural fit. Visit each value x, go to its seat |x| − 1, and flip the sign there. If the seat
is already negative, someone flipped it before you, so x is a second copy.

```python
--8<-- "dsa/worked/l06_3.py:lc442"
```

The `abs` matters: by the time you reach a value, an earlier step may have flipped its sign, and a negative index would quietly
read from the wrong end of the list. The tests compare it with `Counter` on random lists where every value appears at most twice.
The swap version works too: seat everyone, then report the values sitting in the wrong seats.

### LeetCode 41 · First Missing Positive (Hard)

Given an unsorted list of integers, return the smallest positive integer that isn't in it, in O(n) time and O(1) extra memory.

It's listed as Hard, but with this lesson's idea it's short. The key observation is about the size of the answer. A list of n
numbers can contain at most all of 1, 2, ..., n, so the answer is always between 1 and n + 1. That means values below 1 or above
n can never affect it, and the swap version already skips them. Seat the values 1..n, then the first wrong seat gives the answer,
and if every seat is right, the answer is n + 1.

```python
--8<-- "dsa/worked/l06_3.py:lc41"
```

O(n) time by the counting argument above, O(1) extra memory. The tests replay the statement's three examples and compare with
"try 1, 2, 3, ... against a set" on random lists that include zeros, negatives and repeats.

## Mistakes people make

**Swapping with an index that changes mid-swap.** In Python, the one-line swap
`nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]` looks right but is wrong. The right side is evaluated first, then the
targets are assigned *left to right*. So `nums[i]` is overwritten first, and then `nums[nums[i] - 1]` uses the *new* `nums[i]`
to choose its index, writing to the wrong seat. Compute the target index into a variable first, as `cyclic_sort` does with
`home`, and swap with that.

**Forgetting the duplicate check.** Without `nums[home] != nums[i]` (or with `home != i` in its place), two copies of the same
value swap with each other forever.

**Forgetting `abs` in the sign version**, which reads from a negative index after a seat has been marked.

**Using it when values aren't tied to the length.** If a value can be 10⁹, there's no seat for it. Check the constraints first.

**Off-by-one between values and seats.** Value v lives at index v − 1 when values start at 1. If values start at 0 (as in
Missing Number), value v lives at index v, and n has no seat at all.

## Practice

--8<-- "practice-6.3.md"

## Check yourself

??? question "Why is cyclic sort O(n) even though it has a loop inside a loop?"
    Every swap puts at least one value into its correct seat permanently, so there are at most n swaps over the whole run.
    Each pass of the outer loop also does at most one failed check. Total work is O(n).

??? question "In First Missing Positive, why can you ignore values larger than n?"
    The answer is at most n + 1, because n numbers can fill at most the n values 1..n. A value larger than n can't be the
    smallest missing positive, and it can't fill any of the seats 1..n either.

??? question "What goes wrong with `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]`?"
    Python assigns the targets from left to right, so `nums[i]` changes first. The second target then computes its index from
    the new value of `nums[i]` and writes to the wrong place.

??? question "A list of 1,000 numbers between 1 and 10⁹. Is cyclic sort a good fit for finding duplicates?"
    No. Most values have no seat in a list of 1,000, so the trick doesn't apply. Use a set, or sort.

## Follow-ups interviewers ask

??? question "Can you do it without changing the input?"
    Not with this trick, which stores its information in the list. With values in 1..n and a promise of exactly one
    duplicate, Floyd's fast and slow pointers (lesson 11.2) find it without changes. Otherwise use a set, at O(n) memory.

??? question "Can you put the list back the way it was?"
    For the sign version, yes: one more pass taking `abs` of every value restores it. The swap version changes the order, so
    you'd need a copy.

??? question "What if the values are in 0..n − 1 instead of 1..n?"
    Shift the seat rule: value v lives at index v. Everything else is the same.

<div class="done-box" data-lesson="6.3"></div>
