"""Lesson 30.1 worked problems: bit manipulation."""
from collections import Counter

from dsa.u30_extended import add_32bit, bits_up_to, count_set_bits, missing_number
from dsa.worked import lc


def hamming_weight(n: int) -> int:
    return count_set_bits(n)


lc(191, brute=lambda n: bin(n).count("1"), gen=lambda rng: {"n": rng.randint(1, 2**31 - 1)})(hamming_weight)

lc(338, brute=lambda n: [bin(i).count("1") for i in range(n + 1)], gen=lambda rng: {"n": rng.randint(0, 60)})(bits_up_to)


def _gen_missing(rng):
    n = rng.randint(1, 12)
    nums = list(range(n + 1))
    nums.remove(rng.randint(0, n))
    rng.shuffle(nums)
    return {"nums": nums}


lc(268, brute=lambda nums: (set(range(len(nums) + 1)) - set(nums)).pop(), gen=_gen_missing)(missing_number)


def _wrap32(x):
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x >= 1 << 31 else x


lc(371, brute=lambda a, b: _wrap32(a + b),
   gen=lambda rng: {"a": rng.randint(-1000, 1000), "b": rng.randint(-1000, 1000)})(add_32bit)


# --8<-- [start:lc136]
def single_number(nums: list[int]) -> int:
    result = 0
    for x in nums:
        result ^= x          # pairs cancel (a ^ a = 0), and order doesn't matter, so the single one is left
    return result
# --8<-- [end:lc136]


def _gen_pairs(rng, times=2):
    values = rng.sample(range(-20, 21), rng.randint(1, 5))
    nums = [values[0]] + [v for v in values[1:] for _ in range(times)]
    rng.shuffle(nums)
    return {"nums": nums}


lc(136, brute=lambda nums: next(v for v, c in Counter(nums).items() if c == 1), gen=_gen_pairs)(single_number)


# --8<-- [start:lc190]
def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):                 # exactly 32 bits, including leading zeros
        result = (result << 1) | (n & 1)    # take n's lowest bit and append it to result
        n >>= 1
    return result
# --8<-- [end:lc190]


lc(190, brute=lambda n: int(format(n, "032b")[::-1], 2), gen=lambda rng: {"n": rng.randint(0, 2**31 - 2)})(reverse_bits)


# --8<-- [start:lc137]
def single_number_ii(nums: list[int]) -> int:
    result = 0
    for bit in range(32):
        total = sum((x >> bit) & 1 for x in nums)   # how many numbers have this bit set
        if total % 3:                               # the triples contribute a multiple of 3
            result |= 1 << bit
    return result - (1 << 32) if result >= 1 << 31 else result   # read bit 31 as the sign, as a 32-bit int would
# --8<-- [end:lc137]


lc(137, brute=lambda nums: next(v for v, c in Counter(nums).items() if c == 1),
   gen=lambda rng: _gen_pairs(rng, times=3))(single_number_ii)
