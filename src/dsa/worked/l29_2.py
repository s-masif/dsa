"""Lesson 29.2 worked problems: game theory and minimax."""
import itertools
from functools import cache

from dsa.worked import lc


# --8<-- [start:lc292]
def can_win_nim(n: int) -> bool:
    # Positions 4, 8, 12, ... are losing for the player to move: whatever you take (1-3),
    # the opponent takes 4 minus that and hands you the next multiple of 4.
    return n % 4 != 0
# --8<-- [end:lc292]


def _nim_brute(n):
    win = [False] * (n + 1)          # win[s]: the player to move with s stones left can force a win
    for s in range(1, n + 1):
        win[s] = any(not win[s - t] for t in (1, 2, 3) if t <= s)
    return win[n]


lc(292, brute=_nim_brute, gen=lambda rng: {"n": rng.randint(1, 200)})(can_win_nim)


# --8<-- [start:best-margin]
def best_margin(values: list[int]) -> int:
    """Players alternately take a value from either end. Return (first player's total) - (second player's total)
    when both play as well as possible."""
    @cache
    def margin(i: int, j: int) -> int:     # the best margin for whoever moves with values[i..j] left
        if i > j:
            return 0
        # after I take one end, the opponent faces the rest and gets *their* best margin against me
        return max(values[i] - margin(i + 1, j), values[j] - margin(i, j - 1))
    return margin(0, len(values) - 1)
# --8<-- [end:best-margin]


# --8<-- [start:lc486]
def predict_the_winner(nums: list[int]) -> bool:
    return best_margin(nums) >= 0          # a tie counts as a win for player 1
# --8<-- [end:lc486]


def _scores_brute(values, first_to_move=True):
    """Plain minimax over actual scores, no memo: returns (player 1 total, player 2 total)."""
    if not values:
        return 0, 0
    options = []
    for taken, rest in ((values[0], values[1:]), (values[-1], values[:-1])):
        a, b = _scores_brute(rest, not first_to_move)
        options.append((a + taken, b) if first_to_move else (a, b + taken))
    # each player picks the option that maximises their own total minus the other's
    return max(options, key=lambda s: (s[0] - s[1]) if first_to_move else (s[1] - s[0]))


lc(486, brute=lambda nums: (lambda a, b: a >= b)(*_scores_brute(tuple(nums))),
   gen=lambda rng: {"nums": [rng.randint(0, 20) for _ in range(rng.randint(1, 9))]})(predict_the_winner)


# --8<-- [start:lc877]
def stone_game(piles: list[int]) -> bool:
    return best_margin(piles) > 0          # LeetCode's total is odd, so there are no ties
# --8<-- [end:lc877]


def _gen_877(rng):
    piles = [rng.randint(1, 15) for _ in range(2 * rng.randint(1, 4))]
    if sum(piles) % 2 == 0:
        piles[0] += 1                      # the statement promises an odd total
    return {"piles": piles}


lc(877, brute=lambda piles: (lambda a, b: a > b)(*_scores_brute(tuple(piles))), gen=_gen_877)(stone_game)


# --8<-- [start:lc1140]
def stone_game_ii(piles: list[int]) -> int:
    n = len(piles)
    suffix = [0] * (n + 1)                 # suffix[i] = stones in piles[i:]
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + piles[i]

    @cache
    def best(i: int, m: int) -> int:       # the most stones the player to move can get from piles[i:]
        if i + 2 * m >= n:
            return suffix[i]               # allowed to take everything that's left, so do
        # whatever I don't get, the opponent does: minimise what they can collect after my move
        return suffix[i] - min(best(i + x, max(m, x)) for x in range(1, 2 * m + 1))
    return best(0, 1)
# --8<-- [end:lc1140]


def _stone_ii_brute(piles):
    def play(i, m, me_first):              # returns (first player's stones, second player's stones), no memo
        if i == len(piles):
            return 0, 0
        options = []
        for x in range(1, 2 * m + 1):
            if i + x > len(piles):
                break
            a, b = play(i + x, max(m, x), not me_first)
            got = sum(piles[i:i + x])
            options.append((a + got, b) if me_first else (a, b + got))
        return max(options, key=lambda s: s[0] if me_first else s[1])
    return play(0, 1, True)[0]


lc(1140, brute=_stone_ii_brute,
   gen=lambda rng: {"piles": [rng.randint(1, 20) for _ in range(rng.randint(1, 9))]})(stone_game_ii)


# --8<-- [start:lc464]
def can_i_win(maxChoosableInteger: int, desiredTotal: int) -> bool:  # noqa: N803 (LeetCode's names)
    n, desired_total = maxChoosableInteger, desiredTotal
    if n * (n + 1) // 2 < desired_total:
        return False                       # even using every number, nobody can reach the total

    @cache
    def wins(used: int, total: int) -> bool:   # can the player to move force a win? bit k of `used` = k taken
        for k in range(1, n + 1):
            if not used >> k & 1:
                if total + k >= desired_total or not wins(used | 1 << k, total + k):
                    return True            # reach the target now, or leave the opponent a losing position
        return False
    return wins(0, 0)
# --8<-- [end:lc464]


def _can_win_brute(maxChoosableInteger, desiredTotal):  # noqa: N803
    nums, desired_total = range(1, maxChoosableInteger + 1), desiredTotal
    if sum(nums) < desired_total:
        return False

    def wins(left, total):                 # plain game-tree search, no memo; `left` is a tuple of unused numbers
        return any(total + k >= desired_total or not wins(tuple(x for x in left if x != k), total + k) for k in left)
    return wins(tuple(nums), 0)


lc(464, brute=_can_win_brute,
   gen=lambda rng: {"maxChoosableInteger": rng.randint(1, 7), "desiredTotal": rng.randint(0, 30)})(can_i_win)
