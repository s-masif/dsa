"""Lesson 24.3 worked problems: Bellman-Ford and Floyd-Warshall."""
import networkx as nx

from dsa.u21_graphs import bellman_ford, floyd_warshall
from dsa.worked import lc


# --8<-- [start:lc787]
def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    # at most k stops = at most k + 1 flights, so run k + 1 rounds of Bellman-Ford
    dist, _ = bellman_ford(n, [tuple(f) for f in flights], src, max_edges=k + 1)
    return -1 if dist[dst] == float("inf") else dist[dst]
# --8<-- [end:lc787]


def _flights_brute(n, flights, src, dst, k):
    best = float("inf")
    frontier = {src: 0}                      # every walk of exactly `step` flights, cheapest per end city
    for _ in range(k + 1):
        nxt = {}
        for u, cost in frontier.items():
            for a, b, price in flights:
                if a == u and cost + price < nxt.get(b, float("inf")):
                    nxt[b] = cost + price
        frontier = nxt
        best = min(best, frontier.get(dst, float("inf")))
    return -1 if best == float("inf") else best


def _gen_flights(rng):
    n = rng.randint(2, 6)
    pairs = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(1, 12))}
    flights = [[a, b, rng.randint(1, 9)] for a, b in pairs if a != b]
    src, dst = rng.sample(range(n), 2)
    return {"n": n, "flights": flights, "src": src, "dst": dst, "k": rng.randint(0, n - 1)}


lc(787, brute=_flights_brute, gen=_gen_flights)(find_cheapest_price)


# --8<-- [start:lc1334]
def find_the_city(n: int, edges: list[list[int]], distanceThreshold: int) -> int:  # noqa: N803
    both_ways = [(u, v, w) for u, v, w in edges] + [(v, u, w) for u, v, w in edges]   # roads are two-way
    dist = floyd_warshall(n, both_ways)
    best_city, fewest = -1, n + 1
    for city in range(n):
        reachable = sum(1 for other in range(n) if other != city and dist[city][other] <= distanceThreshold)
        if reachable <= fewest:          # "<=" keeps the larger city number when counts tie
            best_city, fewest = city, reachable
    return best_city
# --8<-- [end:lc1334]


def _city_brute(n, edges, distanceThreshold):  # noqa: N803
    g = nx.Graph()
    g.add_nodes_from(range(n))
    for u, v, w in edges:
        g.add_edge(u, v, weight=w)
    counts = []
    for city in range(n):
        d = nx.single_source_dijkstra_path_length(g, city, weight="weight")
        counts.append(sum(1 for other, x in d.items() if other != city and x <= distanceThreshold))
    fewest = min(counts)
    return max(c for c in range(n) if counts[c] == fewest)


def _gen_cities(rng):
    n = rng.randint(2, 6)
    pairs = {tuple(sorted(rng.sample(range(n), 2))) for _ in range(rng.randint(1, 8))}
    return {"n": n, "edges": [[a, b, rng.randint(1, 9)] for a, b in pairs], "distanceThreshold": rng.randint(1, 12)}


lc(1334, brute=_city_brute, gen=_gen_cities)(find_the_city)
