"""Lesson 4.2 worked problems: strings."""
import os

from dsa.worked import lc


# --8<-- [start:lc14]
def longest_common_prefix(strs: list[str]) -> str:
    first = strs[0]
    for i, ch in enumerate(first):        # column by column, using the first word as the guide
        for word in strs[1:]:
            if i == len(word) or word[i] != ch:
                return first[:i]          # column i is the first one that doesn't agree
    return first                          # every column of the first word agreed
# --8<-- [end:lc14]


lc(14, brute=lambda strs: os.path.commonprefix(strs),
   gen=lambda rng: {"strs": ["".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
                             for _ in range(rng.randint(1, 4))]})(longest_common_prefix)


# --8<-- [start:lc151]
def reverse_words(s: str) -> str:
    words = []
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] == " ":      # skip a run of spaces
            i += 1
        start = i
        while i < n and s[i] != " ":      # read one word
            i += 1
        if start < i:
            words.append(s[start:i])
    words.reverse()
    return " ".join(words)
# --8<-- [end:lc151]


lc(151, brute=lambda s: " ".join(reversed(s.split())),
   gen=lambda rng: {"s": "".join(rng.choice("ab  ") for _ in range(rng.randint(1, 12)))})(reverse_words)


# --8<-- [start:lc43]
def multiply(num1: str, num2: str) -> str:
    m, n = len(num1), len(num2)
    digits = [0] * (m + n)                # the product has at most m + n digits
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            # digit i of num1 times digit j of num2 lands in position i + j + 1, carry goes to i + j
            total = digits[i + j + 1] + int(num1[i]) * int(num2[j])
            digits[i + j + 1] = total % 10
            digits[i + j] += total // 10
    out = "".join(map(str, digits)).lstrip("0")
    return out or "0"
# --8<-- [end:lc43]


def _gen_numbers(rng):
    def number():
        n = rng.randint(1, 6)
        return str(rng.randint(10 ** (n - 1) if n > 1 else 0, 10 ** n - 1))
    return {"num1": number(), "num2": number()}


lc(43, brute=lambda num1, num2: str(int(num1) * int(num2)), gen=_gen_numbers)(multiply)
