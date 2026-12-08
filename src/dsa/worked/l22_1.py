"""Lesson 22.1 worked problems: topological sort and cycle detection."""
from collections import deque

import networkx as nx

from dsa.u21_graphs import has_directed_cycle, topological_order
from dsa.worked import lc


def _gen_prereqs(rng):
    n = rng.randint(1, 7)
    pairs = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 9))}
    return {"numCourses": n, "prerequisites": [[a, b] for a, b in pairs if a != b]}


def _course_graph(numCourses, prerequisites):  # noqa: N803
    g = nx.DiGraph()
    g.add_nodes_from(range(numCourses))
    g.add_edges_from((b, a) for a, b in prerequisites)   # [a, b]: take b before a
    return g


# --8<-- [start:lc207]
def can_finish(numCourses: int, prerequisites: list[list[int]]) -> bool:  # noqa: N803
    # [a, b] means "b before a", which is the edge b -> a
    return not has_directed_cycle(numCourses, [(b, a) for a, b in prerequisites])
# --8<-- [end:lc207]


lc(207, brute=lambda numCourses, prerequisites: nx.is_directed_acyclic_graph(  # noqa: N803
    _course_graph(numCourses, prerequisites)), gen=_gen_prereqs)(can_finish)


# --8<-- [start:lc210]
def find_order(numCourses: int, prerequisites: list[list[int]]) -> list[int]:  # noqa: N803
    order = topological_order(numCourses, [(b, a) for a, b in prerequisites])
    return order if order is not None else []    # no valid order: return an empty list
# --8<-- [end:lc210]


def _order_ok(answer, numCourses, prerequisites):  # noqa: N803
    if not nx.is_directed_acyclic_graph(_course_graph(numCourses, prerequisites)):
        return answer == []
    pos = {c: i for i, c in enumerate(answer)}
    return sorted(answer) == list(range(numCourses)) and all(pos[b] < pos[a] for a, b in prerequisites)


lc(210, compare="valid", brute=_order_ok, gen=_gen_prereqs)(find_order)


# --8<-- [start:lc802]
def eventual_safe_nodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    incoming = [[] for _ in range(n)]       # the graph with every edge reversed
    unresolved = [len(out) for out in graph]  # outgoing edges not yet known to lead somewhere safe
    for u, out in enumerate(graph):
        for v in out:
            incoming[v].append(u)
    safe = deque(u for u in range(n) if unresolved[u] == 0)   # terminal nodes are safe
    is_safe = [False] * n
    while safe:                              # Kahn's algorithm, run backwards from the terminal nodes
        v = safe.popleft()
        is_safe[v] = True
        for u in incoming[v]:
            unresolved[u] -= 1
            if unresolved[u] == 0:           # every edge out of u leads to a safe node
                safe.append(u)
    return [u for u in range(n) if is_safe[u]]
# --8<-- [end:lc802]


def _safe_brute(graph):
    g = nx.DiGraph()
    g.add_nodes_from(range(len(graph)))
    g.add_edges_from((u, v) for u, out in enumerate(graph) for v in out)
    on_cycle = {u for comp in nx.strongly_connected_components(g) for u in comp
                if len(comp) > 1 or g.has_edge(u, u)}
    return [u for u in range(len(graph)) if not ({u} | nx.descendants(g, u)) & on_cycle]


lc(802, brute=_safe_brute,
   gen=lambda rng: (lambda n: {"graph": [sorted({rng.randrange(n) for _ in range(rng.randint(0, 3))})
                                         for _ in range(n)]})(rng.randint(1, 7)))(eventual_safe_nodes)


# --8<-- [start:lc2115]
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
# --8<-- [end:lc2115]


def _recipes_brute(recipes, ingredients, supplies):
    have, changed = set(supplies), True
    while changed:
        changed = False
        for r, items in zip(recipes, ingredients):
            if r not in have and all(i in have for i in items):
                have.add(r)
                changed = True
    return [r for r in recipes if r in have]


def _gen_recipes(rng):
    names = [f"r{i}" for i in range(rng.randint(1, 5))]
    basics = [f"s{i}" for i in range(4)]
    ingredients = [sorted(set(rng.sample(basics + names, rng.randint(1, 3))) - {r}) or [basics[0]] for r in names]
    return {"recipes": names, "ingredients": ingredients, "supplies": rng.sample(basics, rng.randint(0, 4))}


lc(2115, compare="sorted", brute=_recipes_brute, gen=_gen_recipes)(find_all_recipes)
