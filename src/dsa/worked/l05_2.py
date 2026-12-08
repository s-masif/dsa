"""Lesson 5.2 worked problems: counting with hash maps."""
from collections import Counter, defaultdict

from dsa.u05_hashing import top_k_frequent
from dsa.worked import lc


def _ransom_brute(ransomNote, magazine):  # noqa: N803 (LeetCode's parameter names)
    letters = list(magazine)
    for ch in ransomNote:
        if ch not in letters:
            return False
        letters.remove(ch)
    return True


# --8<-- [start:lc383]
def can_construct(ransomNote: str, magazine: str) -> bool:  # noqa: N803
    available = Counter(magazine)
    for ch in ransomNote:
        available[ch] -= 1
        if available[ch] < 0:
            return False          # the note needs one more ch than the magazine has
    return True
# --8<-- [end:lc383]


lc(383, brute=_ransom_brute,
   gen=lambda rng: {"ransomNote": "".join(rng.choice("abc") for _ in range(rng.randint(1, 5))),
                    "magazine": "".join(rng.choice("abc") for _ in range(rng.randint(1, 7)))})(can_construct)


def _group_brute(strs):
    groups = []
    for w in strs:
        for g in groups:
            if sorted(g[0]) == sorted(w):
                g.append(w)
                break
        else:
            groups.append([w])
    return groups


# --8<-- [start:lc49]
def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)   # a tuple can be a dict key; a list can't
    return list(groups.values())
# --8<-- [end:lc49]


lc(49, compare="sets", brute=_group_brute,
   gen=lambda rng: {"strs": ["".join(rng.choice("abc") for _ in range(rng.randint(0, 3)))
                             for _ in range(rng.randint(1, 8))]})(group_anagrams)


def _top_k_brute(nums, k):
    counts = Counter(nums)
    return sorted(counts, key=lambda v: -counts[v])[:k]


def _gen_unique_top_k(rng):
    # LeetCode promises a unique answer, so give every value a different count
    values = rng.sample(range(-20, 21), rng.randint(1, 6))
    counts = rng.sample(range(1, 8), len(values))
    nums = [v for v, c in zip(values, counts) for _ in range(c)]
    rng.shuffle(nums)
    return {"nums": nums, "k": rng.randint(1, len(values))}


lc(347, compare="sorted", brute=_top_k_brute, gen=_gen_unique_top_k)(top_k_frequent)
