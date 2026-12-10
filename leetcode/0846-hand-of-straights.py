"""LeetCode 846. Hand of Straights (Medium)
https://leetcode.com/problems/hand-of-straights/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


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


class Solution:
    def isNStraightHand(self, hand, groupSize):
        return is_n_straight_hand(hand=hand, groupSize=groupSize)
