"""Lesson 31.1 worked problems: string matching."""
from dsa.u30_extended import find_all_kmp, prefix_function
from dsa.worked import lc


def str_str(haystack: str, needle: str) -> int:
    found = find_all_kmp(haystack, needle)
    return found[0] if found else -1


def _gen_text(rng, alphabet="ab", n=10):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(1, n)))


lc(28, brute=lambda haystack, needle: haystack.find(needle),
   gen=lambda rng: {"haystack": _gen_text(rng), "needle": _gen_text(rng, n=3)})(str_str)


# --8<-- [start:lc459]
def repeated_substring_pattern(s: str) -> bool:
    border = prefix_function(s)[-1]          # longest proper prefix of s that is also a suffix
    period = len(s) - border                 # the shortest shift that maps s onto itself
    return border > 0 and len(s) % period == 0
# --8<-- [end:lc459]


lc(459, brute=lambda s: any(len(s) % k == 0 and s[:k] * (len(s) // k) == s for k in range(1, len(s))),
   gen=lambda rng: {"s": _gen_text(rng, n=12)})(repeated_substring_pattern)


# --8<-- [start:lc686]
def repeated_string_match(a: str, b: str) -> int:
    times = -(-len(b) // len(a))             # fewest copies whose length is at least len(b)
    for extra in (0, 1):                     # b may also start part-way into the first copy
        if find_all_kmp(a * (times + extra), b):
            return times + extra
    return -1
# --8<-- [end:lc686]


def _repeat_brute(a, b):
    for k in range(1, len(b) // len(a) + 3):
        if b in a * k:
            return k
    return -1


lc(686, brute=_repeat_brute, gen=lambda rng: {"a": _gen_text(rng, n=3), "b": _gen_text(rng, n=7)})(repeated_string_match)


# --8<-- [start:lc214]
def shortest_palindrome(s: str) -> str:
    # The longest palindromic prefix of s is the longest prefix of s that is also a suffix of reversed(s).
    pi = prefix_function(s + "#" + s[::-1])  # "#" stops a border from running across the middle
    keep = pi[-1]                            # length of that longest palindromic prefix
    return s[keep:][::-1] + s                # mirror the rest in front
# --8<-- [end:lc214]


def _shortest_pal_brute(s):
    for k in range(len(s), -1, -1):
        if s[:k] == s[:k][::-1]:
            return s[k:][::-1] + s


lc(214, brute=_shortest_pal_brute, gen=lambda rng: {"s": "".join(rng.choice("ab") for _ in range(rng.randint(0, 10)))}
   )(shortest_palindrome)


# --8<-- [start:lc1044]
def longest_dup_substring(s: str) -> str:
    base, mod = 131, (1 << 61) - 1
    n = len(s)
    prefix, power = [0] * (n + 1), [1] * (n + 1)
    for i, ch in enumerate(s):
        prefix[i + 1] = (prefix[i] * base + ord(ch)) % mod
        power[i + 1] = power[i] * base % mod

    def repeated(length: int) -> int:
        """Start of a substring of this length that appears twice, or -1."""
        seen = {}
        for start in range(n - length + 1):
            h = (prefix[start + length] - prefix[start] * power[length]) % mod   # hash of s[start:start+length]
            for other in seen.get(h, ()):
                if s[other:other + length] == s[start:start + length]:      # confirm: hashes can collide
                    return start
            seen.setdefault(h, []).append(start)
        return -1

    lo, hi, best = 1, n - 1, ""              # if length L repeats, so does every shorter length: binary search
    while lo <= hi:
        mid = (lo + hi) // 2
        start = repeated(mid)
        if start >= 0:
            best, lo = s[start:start + mid], mid + 1
        else:
            hi = mid - 1
    return best
# --8<-- [end:lc1044]


def _dup_ok(answer, s):
    n = len(s)
    longest = max([k for k in range(1, n) for i in range(n - k + 1) if s.find(s[i:i + k], i + 1) != -1] or [0])
    if len(answer) != longest:
        return False
    return longest == 0 or (s.find(answer) != -1 and s.find(answer, s.find(answer) + 1) != -1)


lc(1044, compare="valid", brute=_dup_ok, gen=lambda rng: {"s": "".join(rng.choice("abc") for _ in range(rng.randint(2, 12)))}
   )(longest_dup_substring)
