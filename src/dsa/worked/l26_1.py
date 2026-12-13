"""Lesson 26.1 worked problems: greedy choices and exchange arguments."""
import itertools
from collections import Counter, deque

from dsa.u26_greedy_dp import can_reach_end, gas_station_start, max_non_overlapping, min_jumps
from dsa.worked import lc


def _jump_dist(nums):
    dist = {0: 0}
    q = deque([0])
    while q:
        i = q.popleft()
        for j in range(i + 1, min(len(nums), i + nums[i] + 1)):
            if j not in dist:
                dist[j] = dist[i] + 1
                q.append(j)
    return dist.get(len(nums) - 1)


def jump_game(nums: list[int]) -> bool:
    return can_reach_end(nums)


lc(55, brute=lambda nums: _jump_dist(nums) is not None,
   gen=lambda rng: {"nums": [rng.randint(0, 3) for _ in range(rng.randint(1, 10))]})(jump_game)


def jump_game_ii(nums: list[int]) -> int:
    return min_jumps(nums)


def _gen_reachable(rng):
    while True:
        nums = [rng.randint(0, 3) for _ in range(rng.randint(1, 10))]
        if _jump_dist(nums) is not None:   # the problem promises the end can be reached
            return {"nums": nums}


lc(45, brute=_jump_dist, gen=_gen_reachable)(jump_game_ii)


def _gas_brute(gas, cost):
    n = len(gas)
    for start in range(n):
        tank = 0
        for step in range(n):
            i = (start + step) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                break
        else:
            return start
    return -1


lc(134, brute=_gas_brute,
   gen=lambda rng: (lambda n: {"gas": [rng.randint(0, 5) for _ in range(n)],
                               "cost": [rng.randint(0, 5) for _ in range(n)]})(rng.randint(1, 7)))(gas_station_start)


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    return len(intervals) - max_non_overlapping(intervals)   # keep as many as possible, remove the rest


def _erase_brute(intervals):
    for keep in range(len(intervals), 0, -1):
        for subset in itertools.combinations(sorted(intervals, key=lambda iv: iv[0]), keep):
            if all(a[1] <= b[0] for a, b in zip(subset, subset[1:])):   # touching is not overlapping here
                return len(intervals) - keep
    return len(intervals)


lc(435, brute=_erase_brute,
   gen=lambda rng: {"intervals": [(lambda a: [a, a + rng.randint(1, 4)])(rng.randint(0, 8))
                                  for _ in range(rng.randint(1, 7))]})(erase_overlap_intervals)


# --8<-- [start:lc455]
def find_content_children(g: list[int], s: list[int]) -> int:
    g, s = sorted(g), sorted(s)
    child = 0
    for cookie in s:                       # smallest cookies first
        if child < len(g) and cookie >= g[child]:
            child += 1                     # it satisfies the least greedy child still waiting
    return child
# --8<-- [end:lc455]


def _cookies_brute(g, s):
    """Try every one-to-one assignment of cookies to children."""
    best = 0
    if len(s) <= len(g):
        for kids in itertools.permutations(range(len(g)), len(s)):
            best = max(best, sum(s[j] >= g[k] for j, k in enumerate(kids)))
    else:
        for cookies in itertools.permutations(range(len(s)), len(g)):
            best = max(best, sum(s[c] >= g[k] for k, c in enumerate(cookies)))
    return best


lc(455, brute=_cookies_brute,
   gen=lambda rng: {"g": [rng.randint(1, 5) for _ in range(rng.randint(1, 5))],
                    "s": [rng.randint(1, 5) for _ in range(rng.randint(0, 5))]})(find_content_children)


# --8<-- [start:lc452]
def find_min_arrow_shots(points: list[list[int]]) -> int:
    arrows, last_shot = 0, float("-inf")
    for start, end in sorted(points, key=lambda p: p[1]):   # by where each balloon ends
        if start > last_shot:              # not burst by the last arrow
            arrows += 1
            last_shot = end                # shoot as far right as possible while still hitting it
    return arrows
# --8<-- [end:lc452]


def _arrows_brute(points):
    xs = sorted({p[1] for p in points})    # some optimal set of arrows sits at balloon ends
    for k in range(1, len(points) + 1):
        for shots in itertools.combinations(xs, k):
            if all(any(a <= x <= b for x in shots) for a, b in points):
                return k


lc(452, brute=_arrows_brute,
   gen=lambda rng: {"points": [(lambda a: [a, a + rng.randint(0, 4)])(rng.randint(0, 8))
                               for _ in range(rng.randint(1, 6))]})(find_min_arrow_shots)


# --8<-- [start:lc763]
def partition_labels(s: str) -> list[int]:
    last = {ch: i for i, ch in enumerate(s)}   # where each letter appears for the last time
    sizes, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])           # this part must reach at least to ch's last copy
        if i == end:                       # nothing in the part appears later: cut here
            sizes.append(end - start + 1)
            start = i + 1
    return sizes
# --8<-- [end:lc763]


def _labels_brute(s):
    best = None
    for cuts in itertools.product((0, 1), repeat=len(s) - 1):
        parts, cur = [], s[0]
        for ch, cut in zip(s[1:], cuts):
            if cut:
                parts.append(cur)
                cur = ch
            else:
                cur += ch
        parts.append(cur)
        if all(not set(a) & set(b) for a, b in itertools.combinations(parts, 2)):
            if best is None or len(parts) > len(best):
                best = parts
    return [len(p) for p in best]


lc(763, brute=_labels_brute,
   gen=lambda rng: {"s": "".join(rng.choice("abcd") for _ in range(rng.randint(1, 9)))})(partition_labels)


# --8<-- [start:lc678]
def check_valid_string(s: str) -> bool:
    low = high = 0                         # the fewest and the most "(" that could be open right now
    for ch in s:
        if ch == "(":
            low, high = low + 1, high + 1
        elif ch == ")":
            low, high = low - 1, high - 1
        else:                              # "*": a ")" (lowers), a "(" (raises), or nothing
            low, high = low - 1, high + 1
        if high < 0:
            return False                   # even with every "*" as "(", too many ")"
        low = max(low, 0)                  # we never need to assume a negative number open
    return low == 0                        # some choice closes everything
# --8<-- [end:lc678]


def _paren_brute(s):
    stars = [i for i, ch in enumerate(s) if ch == "*"]
    for choice in itertools.product("()", repeat=len(stars)) if stars else [()]:
        for keep in itertools.product((True, False), repeat=len(stars)) if stars else [()]:
            chars = list(s)
            for i, ch, k in zip(stars, choice, keep):
                chars[i] = ch if k else ""
            depth = 0
            for ch in chars:
                depth += {"(": 1, ")": -1}.get(ch, 0)
                if depth < 0:
                    break
            else:
                if depth == 0:
                    return True
    return False


lc(678, brute=_paren_brute,
   gen=lambda rng: {"s": "".join(rng.choice("()*") for _ in range(rng.randint(1, 7)))})(check_valid_string)


# --8<-- [start:lc846]
def is_n_straight_hand(hand: list[int], groupSize: int) -> bool:  # noqa: N803
    if len(hand) % groupSize:
        return False
    count = Counter(hand)
    for card in sorted(count):             # the smallest card left must start a group
        need = count[card]
        if need:
            for c in range(card, card + groupSize):
                if count[c] < need:
                    return False           # not enough of c to continue every group starting at `card`
                count[c] -= need
    return True
# --8<-- [end:lc846]


def _straights_brute(hand, groupSize):  # noqa: N803
    if not hand:
        return True
    if len(hand) % groupSize:
        return False
    low = min(hand)
    rest = list(hand)
    for c in range(low, low + groupSize):
        if c not in rest:
            return False
        rest.remove(c)
    return _straights_brute(rest, groupSize)


lc(846, brute=_straights_brute,
   gen=lambda rng: {"hand": [rng.randint(1, 6) for _ in range(rng.randint(1, 9))],
                    "groupSize": rng.randint(1, 3)})(is_n_straight_hand)


# --8<-- [start:lc1899]
def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    reached = [False, False, False]
    for t in triplets:
        if all(t[i] <= target[i] for i in range(3)):   # safe to use: it can't push any value past the target
            for i in range(3):
                if t[i] == target[i]:
                    reached[i] = True
    return all(reached)
# --8<-- [end:lc1899]


def _triplets_brute(triplets, target):
    for r in range(1, len(triplets) + 1):
        for chosen in itertools.combinations(triplets, r):
            if [max(t[i] for t in chosen) for i in range(3)] == target:
                return True
    return False


lc(1899, brute=_triplets_brute,
   gen=lambda rng: {"triplets": [[rng.randint(1, 4) for _ in range(3)] for _ in range(rng.randint(1, 6))],
                    "target": [rng.randint(1, 4) for _ in range(3)]})(merge_triplets)
