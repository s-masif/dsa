"""Lesson 33.1 worked problems: advanced graph algorithms."""
from collections import Counter

import networkx as nx

from dsa.u30_extended import bridges, eulerian_path
from dsa.worked import lc


def critical_connections(n: int, connections: list[list[int]]) -> list[list[int]]:
    return [list(e) for e in bridges(n, [tuple(c) for c in connections])]


def _bridges_brute(n, connections):
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(map(tuple, connections))
    return [sorted(e) for e in nx.bridges(g)]


def _gen_connected(rng):
    n = rng.randint(2, 8)
    edges = {tuple(sorted((i, rng.randrange(i)))) for i in range(1, n)}
    for _ in range(rng.randint(0, n)):
        a, b = rng.sample(range(n), 2)
        edges.add(tuple(sorted((a, b))))
    return {"n": n, "connections": [list(e) for e in edges]}


lc(1192, compare="sets", brute=_bridges_brute, gen=_gen_connected)(critical_connections)


# --8<-- [start:lc332]
def find_itinerary(tickets: list[list[str]]) -> list[str]:
    # Every ticket is a directed edge that must be used exactly once: an Eulerian path from "JFK",
    # visiting neighbours in alphabetical order to get the smallest itinerary.
    return eulerian_path([tuple(t) for t in tickets], "JFK")
# --8<-- [end:lc332]


def _itinerary_ok(answer, tickets):
    used = Counter(zip(answer, answer[1:]))
    if answer[:1] != ["JFK"] or used != Counter(map(tuple, tickets)):
        return False
    # smallest: compare with a brute force over all valid orders (small inputs only)
    best = None

    def walk(node, left, path):
        nonlocal best
        if not left:
            if best is None or path < best:
                best = path[:]
            return
        for (a, b) in sorted(set(left)):
            if a == node:
                left[(a, b)] -= 1
                if not left[(a, b)]:
                    del left[(a, b)]
                walk(b, left, path + [b])
                left[(a, b)] += 1
    walk("JFK", Counter(map(tuple, tickets)), ["JFK"])
    return answer == best


def _gen_tickets(rng):
    airports = ["JFK", "ATL", "SFO", "LAX"]
    path = ["JFK"] + [rng.choice(airports) for _ in range(rng.randint(1, 6))]
    tickets = [[a, b] for a, b in zip(path, path[1:]) if a != b]
    return {"tickets": tickets or [["JFK", "ATL"]]}


lc(332, compare="valid", brute=_itinerary_ok, gen=_gen_tickets, trials=150)(find_itinerary)


# --8<-- [start:lc2097]
def valid_arrangement(pairs: list[list[int]]) -> list[list[int]]:
    balance = Counter()                     # out-degree minus in-degree for every number
    for a, b in pairs:
        balance[a] += 1
        balance[b] -= 1
    # Start where one more edge leaves than arrives, if there is such a node; otherwise anywhere.
    start = next((v for v, d in balance.items() if d == 1), pairs[0][0])
    path = eulerian_path([tuple(p) for p in pairs], start)
    return [[a, b] for a, b in zip(path, path[1:])]
# --8<-- [end:lc2097]


def _arrangement_ok(answer, pairs):
    return (Counter(map(tuple, answer)) == Counter(map(tuple, pairs))
            and all(answer[i][1] == answer[i + 1][0] for i in range(len(answer) - 1)))


def _gen_pairs(rng):
    path = [rng.randint(0, 5)]
    for _ in range(rng.randint(1, 8)):
        path.append(rng.choice([v for v in range(6) if v != path[-1]]))
    pairs = [[a, b] for a, b in zip(path, path[1:])]
    rng.shuffle(pairs)
    return {"pairs": pairs}


lc(2097, compare="valid", brute=_arrangement_ok, gen=_gen_pairs)(valid_arrangement)
