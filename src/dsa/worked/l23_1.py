"""Lesson 23.1 worked problems: Union-Find."""
import networkx as nx

from dsa.u21_graphs import DisjointSets
from dsa.worked import lc


# --8<-- [start:lc684]
def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    sets = DisjointSets(len(edges) + 1)      # nodes are numbered 1..n, and a tree plus one edge has n edges
    answer = []
    for a, b in edges:
        if not sets.union(a, b):
            answer = [a, b]                  # a and b were already connected: this edge closes a cycle
    return answer                            # the last such edge in the input, as the problem asks
# --8<-- [end:lc684]


def _redundant_brute(edges):
    for i in range(len(edges) - 1, -1, -1):  # the last edge whose removal leaves a tree
        g = nx.Graph()
        g.add_nodes_from(range(1, len(edges) + 1))
        g.add_edges_from(map(tuple, edges[:i] + edges[i + 1:]))
        if nx.is_tree(g):
            return edges[i]


def _gen_tree_plus_one(rng):
    n = rng.randint(3, 8)
    edges = [[rng.randint(1, i - 1), i] for i in range(2, n + 1)]   # a random tree on 1..n
    while True:
        a, b = sorted(rng.sample(range(1, n + 1), 2))
        if [a, b] not in edges and [b, a] not in edges:
            edges.append([a, b])
            break
    rng.shuffle(edges)
    return {"edges": [sorted(e) for e in edges]}


lc(684, brute=_redundant_brute, gen=_gen_tree_plus_one)(find_redundant_connection)


# --8<-- [start:lc990]
def equations_possible(equations: list[str]) -> bool:
    sets = DisjointSets(26)
    for eq in equations:                     # first merge everything that must be equal
        if eq[1] == "=":
            sets.union(ord(eq[0]) - 97, ord(eq[3]) - 97)
    for eq in equations:                     # then every "!=" must be between different groups
        if eq[1] == "!" and sets.find(ord(eq[0]) - 97) == sets.find(ord(eq[3]) - 97):
            return False
    return True
# --8<-- [end:lc990]


def _equations_brute(equations):
    letters = sorted({e[0] for e in equations} | {e[3] for e in equations})
    g = nx.Graph()
    g.add_nodes_from(letters)
    g.add_edges_from((e[0], e[3]) for e in equations if e[1] == "=")
    group = {x: i for i, comp in enumerate(nx.connected_components(g)) for x in comp}
    return all(group[e[0]] != group[e[3]] for e in equations if e[1] == "!")


lc(990, brute=_equations_brute,
   gen=lambda rng: {"equations": [rng.choice("abcd") + rng.choice(["==", "!="]) + rng.choice("abcd")
                                  for _ in range(rng.randint(1, 6))]})(equations_possible)


# --8<-- [start:lc721]
def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    sets = DisjointSets(len(accounts))
    owner = {}                               # email -> first account that listed it
    for i, account in enumerate(accounts):
        for email in account[1:]:
            if email in owner:
                sets.union(i, owner[email])  # a shared email means the same person
            else:
                owner[email] = i
    emails_of = {}                           # group root -> all its emails
    for email, i in owner.items():
        emails_of.setdefault(sets.find(i), []).append(email)
    return [[accounts[root][0]] + sorted(emails) for root, emails in emails_of.items()]
# --8<-- [end:lc721]


def _merge_brute(accounts):
    g = nx.Graph()
    for i, account in enumerate(accounts):
        g.add_node(("acct", i))
        for email in account[1:]:
            g.add_edge(("acct", i), ("mail", email))
    out = []
    for comp in nx.connected_components(g):
        first = min(i for kind, i in comp if kind == "acct")
        out.append([accounts[first][0]] + sorted(x for kind, x in comp if kind == "mail"))
    return out


def _gen_accounts(rng):
    accounts = []
    for _ in range(rng.randint(1, 6)):
        name = rng.choice(["Ann", "Bo"])
        emails = sorted({f"{name.lower()}{rng.randint(1, 4)}@x" for _ in range(rng.randint(1, 3))})
        accounts.append([name] + emails)   # emails carry the name, so a shared email means the same name
    return {"accounts": accounts}


lc(721, compare="sorted", brute=_merge_brute, gen=_gen_accounts)(accounts_merge)
