"""LeetCode 2115. Find All Possible Recipes from Given Supplies (Medium)
https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/

Explained in lesson 22.1: https://s-masif.github.io/dsa/graphs/topological-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def find_all_recipes(recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
    needed_by = {}                                    # item -> recipes that use it
    missing = {}                                      # recipe -> ingredients not yet available
    for recipe, items in zip(recipes, ingredients):
        missing[recipe] = len(items)
        for item in items:
            needed_by.setdefault(item, []).append(recipe)
    ready = deque(supplies)                           # things we can already make or have
    made = []
    while ready:
        item = ready.popleft()
        for recipe in needed_by.get(item, []):
            missing[recipe] -= 1
            if missing[recipe] == 0:                  # every ingredient is available: we can make it
                made.append(recipe)
                ready.append(recipe)                  # and it may be an ingredient of other recipes
    return made


class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        return find_all_recipes(recipes=recipes, ingredients=ingredients, supplies=supplies)
