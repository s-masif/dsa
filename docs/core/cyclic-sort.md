# 6.3 Index as a hash: cyclic sort

*Core · about 50 minutes · builds on [4.1](arrays.md), [5.1](hash-maps.md), [6.2](two-pointers-same-direction.md)*

Some problems give you a list of length n whose values are all in the range 1 to n, or nearly so. Then they ask what is missing, what is repeated, or
what is in the wrong place.

A set answers all of these questions in O(n) time, but it uses O(n) extra memory. Interviewers often ask next: "can you do it without the extra memory?"

The trick that answers yes uses two facts:

- The list itself already has n *seats* (positions), numbered 0 to n − 1.
- Each value v has a natural seat: index v − 1.

Move every value into its own seat. Then any seat that holds the wrong value tells you something, and you never needed a second structure. This idea is
called *cyclic sort*, or, more generally, *using the index as a hash*.

This lesson shows two versions:

1. the sorting version, which moves values;
2. a version that marks seats with a minus sign, instead of moving values.

Both are short. But each has a subtle detail that catches people, and this lesson points at each one.

## The idea: every value has a seat

Picture a cinema with n seats, numbered 1 to n. There are n people, and each person has a ticket with a seat number on it. Some tickets are duplicates,
so some seats will stay empty.

Walk along the row. At each seat:

1. If the person in front of you is in the wrong seat, send them to the seat on their ticket. The person who was sitting there comes back to you instead.
2. Repeat step 1 until the person in front of you is in the correct seat, or has a ticket for a seat that is already correctly filled (a duplicate).
3. Then move on to the next seat.

In code, "seat k" is index k − 1:

```python
--8<-- "dsa/worked/l06_3.py:cyclic-sort"
```

Step through it on [3, 4, −1, 1], the first example of First Missing Positive below:

<div class="stepper" data-trace="cyclic-sort"></div>

What each important line does:

- `while 1 <= nums[i] <= n and ...`: only values from 1 to n have a seat. Zeros, negative numbers and values larger than n are left where they are.
- `nums[nums[i] - 1] != nums[i]`: stop when the target seat already holds the same value (see below).
- `home = nums[i] - 1`: calculate the target seat first. The section "Mistakes people make" explains why this line is necessary.
- The swap sends `nums[i]` to its seat, and brings the old occupant of that seat back to position i, to be checked next.

After this runs, every value v from 1 to n that occurs in the list is at index v − 1. The other seats hold two kinds of values:

- the duplicates;
- the values outside 1..n (zeros, negatives, very large numbers), which were skipped because they have no seat.

**Why it is O(n), even with the inner loop.** For one i, the `while` loop can run many times, so the code looks quadratic. But count the swaps over the whole
run:

1. Every swap puts at least one value into its correct seat for good.
2. A value in its correct seat is never moved again.
3. So there are at most n swaps in total, plus n checks that fail (one for each i).

That is O(n) time and O(1) extra memory.

**Why the loop cannot run forever.** The condition `nums[nums[i] - 1] != nums[i]` stops the loop when the target seat already holds the same value. Without that
check, two copies of the same value would swap with each other forever.

## The second way: mark the seat with a sign

Sometimes you may not reorder the list. Or you only need to know *whether* each value was seen. Then, instead of moving values, you can leave a mark in the
seat.

If the values are all positive, a minus sign is a free bit of storage:

- Make `nums[v - 1]` negative to record "v has been seen".
- When you later read a value that may already be marked, use its absolute value, `abs(...)`.

The two versions answer the same kind of question:

- The sign version is often shorter.
- The swap version also handles values outside 1..n without trouble. That is important for First Missing Positive below.

Both versions change the input list. Say that out loud in an interview. If the caller needs the list unchanged, you can remove the signs at the end with one more
pass.

## The kinds of index-as-a-hash problems

**What is missing?** Place every value. Then any seat k whose value is not k + 1 belongs to a missing number. Examples: Find All Numbers Disappeared in an Array
below, and Missing Number (268), which lesson 30.1 also solves with XOR.

**What is repeated?** After placing, the values in the wrong seats are the extra copies. Or, with signs: if a seat is already negative when you try to mark it,
you have seen the value before. Examples: Find All Duplicates in an Array and Set Mismatch below.

Find the Duplicate Number (287) also belongs here. But it does not allow you to change the list, so the index trick is not allowed there. Lesson 11.2 solves it with
fast and slow pointers instead.

**The smallest positive integer that is absent.** Only the values 1..n can matter, because n numbers cannot fill more than n seats. So everything else is ignored.
Example: First Missing Positive below.

## Spotting it in a problem

Three clues together point to this lesson:

- the values are bounded by the length, as in "integers in the range [1, n]" or "0 to n";
- the question is about missing, duplicate or misplaced values;
- the follow-up asks for O(1) extra memory, or O(n) time without sorting.

If the values are not tied to the length (for example, values up to 10⁹ in a list of 1,000), there is no seat for each value. Then a set, or sorting, is the
correct tool instead.

## Worked problems

### LeetCode 448 · Find All Numbers Disappeared in an Array (Easy)

You get a list of n numbers, each between 1 and n. Some appear twice, and some do not appear at all. Return the numbers from 1 to n that do not appear.

This is the plain version. Seat everyone. Then walk the seats: a seat with the wrong occupant is a seat whose owner never came.

```python
--8<-- "dsa/worked/l06_3.py:lc448"
```

**Cost.** O(n) time, and no extra memory apart from the answer. (LeetCode's follow-up says that the returned list does not count.)

The tests run the statement's examples again, and compare the function with an answer based on a set, on random lists.

### LeetCode 645 · Set Mismatch (Easy)

The list should hold 1 to n, but one number was overwritten by a copy of another. Return the duplicated number and the missing one, in that order.

After you seat everyone, exactly one seat k is wrong:

- Its owner, k + 1, is the missing number.
- The value sitting in it is the extra copy. It could not go to its own seat, because its twin was already there.

```python
--8<-- "dsa/worked/l06_3.py:lc645"
```

**Cost.** O(n) time and O(1) memory.

There are also clever answers that use sums or XOR, with the ideas of lesson 30.1. But this one explains itself. The tests compare it with counting, on random lists
made by overwriting one value.

### LeetCode 442 · Find All Duplicates in an Array (Medium)

You get a list of n numbers in 1..n, where each number appears once or twice. Return every number that appears twice. Use O(n) time and only constant extra memory.

This time, the sign version fits naturally. For each value x:

1. Go to its seat, |x| − 1.
2. If the seat is already negative, someone marked it before you, so x is a second copy.
3. Otherwise, make the seat negative.

```python
--8<-- "dsa/worked/l06_3.py:lc442"
```

**The `abs` is necessary.** When you reach a value, an earlier step may already have made it negative. A negative index would then read from the wrong end of the
list, and Python would not warn you.

**Cost.** O(n) time and O(1) extra memory, apart from the answer.

The tests compare it with `Counter`, on random lists where every value appears at most twice. The swap version also works: seat everyone, then report the values in
the wrong seats.

### LeetCode 41 · First Missing Positive (Hard)

You get an unsorted list of integers. Return the smallest positive integer that is not in it, in O(n) time and O(1) extra memory.

It is listed as Hard, but with this lesson's idea it is short. The key observation is about the size of the answer:

1. A list of n numbers can contain at most all of 1, 2, ..., n.
2. So the answer is always between 1 and n + 1.
3. So values below 1 or above n can never affect it. The swap version already skips them.

The method: seat the values 1..n. The first wrong seat gives the answer. If every seat is correct, the answer is n + 1.

```python
--8<-- "dsa/worked/l06_3.py:lc41"
```

**Cost.** O(n) time by the counting argument above, and O(1) extra memory.

The tests run the statement's three examples again. They also compare the function with "try 1, 2, 3, ... against a set", on random lists that include zeros,
negatives and repeats.

## Mistakes people make

**Swapping with an index that changes during the swap.** In Python, the one-line swap `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]` looks correct, but
it is wrong. Python does it in this order:

1. It evaluates the right side first.
2. Then it assigns the targets *from left to right*. So `nums[i]` is overwritten first.
3. Then `nums[nums[i] - 1]` uses the *new* `nums[i]` to choose its index, and writes to the wrong seat.

The fix: calculate the target index into a variable first, as `cyclic_sort` does with `home`, and swap with that.

**Forgetting the duplicate check.** Without `nums[home] != nums[i]` (or with `home != i` instead of it), two copies of the same value swap with each other forever.

**Forgetting `abs` in the sign version.** Then, after a seat is marked, the code reads from a negative index.

**Using it when the values are not tied to the length.** If a value can be 10⁹, there is no seat for it. Check the limits first.

**Off-by-one between values and seats.** When values start at 1, value v lives at index v − 1. When values start at 0 (as in Missing Number), value v lives at index
v, and the value n has no seat at all.

## Practice

--8<-- "practice-6.3.md"

## Check yourself

??? question "Why is cyclic sort O(n) even though it has a loop inside a loop?"
    Every swap puts at least one value into its correct seat for good, so there are at most n swaps over the whole run. Each pass of the outer loop also does at most
    one failed check. The total work is O(n).

??? question "In First Missing Positive, why can you ignore values larger than n?"
    The answer is at most n + 1, because n numbers can fill at most the n values 1..n. A value larger than n cannot be the smallest missing positive, and it cannot
    fill any of the seats 1..n either.

??? question "What goes wrong with `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]`?"
    Python assigns the targets from left to right, so `nums[i]` changes first. The second target then calculates its index from the new value of `nums[i]`, and
    writes to the wrong place.

??? question "A list of 1,000 numbers between 1 and 10⁹. Is cyclic sort a good fit for finding duplicates?"
    No. In a list of 1,000, most values have no seat, so the trick does not apply. Use a set, or sort.

## Follow-ups interviewers ask

??? question "Can you do it without changing the input?"
    Not with this trick, because it stores its information in the list. When n + 1 values are in 1..n and only one value is repeated (as in Find the Duplicate
    Number), Floyd's fast and slow pointers (lesson 11.2) find it without changes. Otherwise, use a set, at O(n) memory.

??? question "Can you put the list back the way it was?"
    For the sign version, yes: one more pass that takes `abs` of every value restores it. The swap version changes the order, so you would need a copy.

??? question "What if the values are in 0..n − 1 instead of 1..n?"
    Shift the seat rule: value v lives at index v. Everything else is the same.

<div class="done-box" data-lesson="6.3"></div>
