import itertools
import math
import random
from collections import Counter

from dsa.u30_extended import (Fenwick, LFUCache, LRUCache, LRUCacheSimple, SegmentTree, WeightedPicker, add_32bit,
                              bits_up_to, bridges, build_sparse_table, count_set_bits, eulerian_path,
                              find_all_kmp, find_all_rabin_karp, gcd, max_bipartite_matching, missing_number,
                              power_mod, prefix_function, primes_up_to, reservoir_sample, sparse_min,
                              strongly_connected_components, z_function)

rng = random.Random(25)


def to_int32(x):
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x >= 1 << 31 else x


def test_bits():
    for x in range(0, 3000):
        assert count_set_bits(x) == bin(x).count("1")
    assert bits_up_to(300) == [bin(i).count("1") for i in range(301)]
    for _ in range(500):
        n = rng.randint(1, 20)
        vals = list(range(n + 1))
        miss = vals.pop(rng.randrange(n + 1))
        rng.shuffle(vals)
        assert missing_number(vals) == miss
        a, b = rng.randint(-2**31, 2**31 - 1), rng.randint(-2**31, 2**31 - 1)
        assert add_32bit(a, b) == to_int32(a + b)


def test_string_matching():
    for _ in range(2000):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 15)))
        pat = "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
        ref = [i for i in range(len(text) - len(pat) + 1) if text[i:i + len(pat)] == pat]
        assert find_all_kmp(text, pat) == find_all_rabin_karp(text, pat) == ref
        s = text
        assert prefix_function(s) == [max([k for k in range(1, i + 1) if s[:k] == s[i + 1 - k:i + 1]] or [0])
                                      for i in range(len(s))]
        z = z_function(s)
        assert all(z[i] == next((k for k in range(len(s) - i + 1) if k == len(s) - i or s[k] != s[i + k]), 0)
                   for i in range(1, len(s)))


def test_range_structures():
    for _ in range(200):
        n = rng.randint(1, 20)
        a = [rng.randint(-9, 9) for _ in range(n)]
        fw, st = Fenwick(n), SegmentTree(a[:])
        for i, v in enumerate(a):
            fw.add(i, v)
        table = build_sparse_table(a)
        for _ in range(50):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            assert sparse_min(table, l, r) == min(a[l:r + 1])
        for _ in range(60):
            if rng.random() < 0.5:
                i, v = rng.randrange(n), rng.randint(-9, 9)
                fw.add(i, v - a[i])
                st.set(i, v)
                a[i] = v
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            assert fw.range_sum(l, r) == sum(a[l:r + 1])
            assert st.query(l, r) == min(a[l:r + 1])


def reach_sets(n, edges):
    reach = [{i} for i in range(n)]
    changed = True
    while changed:
        changed = False
        for u, v in edges:
            for s in reach:
                if u in s and v not in s:
                    s.add(v)
                    changed = True
    return reach


def connected_count(n, edges):
    und = edges + [(v, u) for u, v in edges]
    return len({frozenset(s) for s in reach_sets(n, und)})


def test_graphs():
    for _ in range(300):
        n = rng.randint(1, 7)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 10))]
        reach = reach_sets(n, edges)
        ref = {frozenset(v for v in range(n) if v in reach[u] and u in reach[v]) for u in range(n)}
        assert {frozenset(c) for c in strongly_connected_components(n, edges)} == ref
        simple = list({tuple(sorted(e)) for e in edges if e[0] != e[1]})
        base = connected_count(n, simple)
        ref_b = sorted(e for i, e in enumerate(simple) if connected_count(n, simple[:i] + simple[i + 1:]) > base)
        assert bridges(n, simple) == ref_b
    tickets = [("MUC", "LHR"), ("JFK", "MUC"), ("SFO", "SJC"), ("LHR", "SFO")]
    assert eulerian_path(tickets, "JFK") == ["JFK", "MUC", "LHR", "SFO", "SJC"]
    t2 = [("JFK", "SFO"), ("JFK", "ATL"), ("SFO", "ATL"), ("ATL", "JFK"), ("ATL", "SFO")]
    assert eulerian_path(t2, "JFK") == ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    for _ in range(300):
        L, R = rng.randint(1, 5), rng.randint(1, 5)
        adj = [sorted(rng.sample(range(R), rng.randint(0, R))) for _ in range(L)]
        best = 0
        for k in range(min(L, R), 0, -1):
            for lefts in itertools.combinations(range(L), k):
                for rights in itertools.permutations(range(R), k):
                    if all(r in adj[l] for l, r in zip(lefts, rights)):
                        best = k
                        break
                if best:
                    break
            if best:
                break
        assert max_bipartite_matching(L, adj, R) == best


def test_number_theory():
    for _ in range(2000):
        a, b = rng.randint(-100, 100), rng.randint(-100, 100)
        assert gcd(a, b) == math.gcd(a, b)
        base, e, m = rng.randint(0, 50), rng.randint(0, 60), rng.randint(1, 97)
        assert power_mod(base, e, m) == pow(base, e, m)
    for n in range(0, 200):
        assert primes_up_to(n) == [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
    # modular inverse via Fermat for a prime modulus equals Python's pow(a, -1, p)
    p = 10**9 + 7
    for a in (2, 3, 12345, 999999):
        assert power_mod(a, p - 2, p) == pow(a, -1, p) and a * pow(a, -1, p) % p == 1


def test_randomness_is_fair():
    r = random.Random(26)
    counts = Counter(reservoir_sample(range(5), rng=r) for _ in range(50_000))
    assert set(counts) == set(range(5)) and all(abs(c / 50_000 - 0.2) < 0.01 for c in counts.values())
    picker = WeightedPicker([1, 3, 6], rng=r)
    counts = Counter(picker.pick() for _ in range(60_000))
    for i, w in enumerate([1, 3, 6]):
        assert abs(counts[i] / 60_000 - w / 10) < 0.01


def test_caches():
    for _ in range(300):
        cap = rng.randint(1, 4)
        a, b, ref_order, ref = LRUCacheSimple(cap), LRUCache(cap), [], {}
        lfu = LFUCache(cap)
        lfu_ref, lfu_freq, lfu_time, clock = {}, {}, {}, 0
        for _ in range(60):
            k = rng.randint(0, 6)
            clock += 1
            if rng.random() < 0.5:
                v = rng.randint(0, 99)
                a.put(k, v)
                b.put(k, v)
                if k in ref:
                    ref_order.remove(k)
                ref[k] = v
                ref_order.append(k)
                if len(ref) > cap:
                    del ref[ref_order.pop(0)]
                # LFU reference
                if k in lfu_ref:
                    lfu_ref[k] = v
                    lfu_freq[k] += 1
                else:
                    if len(lfu_ref) == cap:
                        victim = min(lfu_ref, key=lambda x: (lfu_freq[x], lfu_time[x]))
                        del lfu_ref[victim], lfu_freq[victim], lfu_time[victim]
                    lfu_ref[k], lfu_freq[k] = v, 1
                lfu_time[k] = clock
                lfu.put(k, v)
            else:
                exp = ref.get(k, -1)
                if k in ref:
                    ref_order.remove(k)
                    ref_order.append(k)
                assert a.get(k) == b.get(k) == exp
                exp_lfu = lfu_ref.get(k, -1)
                if k in lfu_ref:
                    lfu_freq[k] += 1
                    lfu_time[k] = clock
                assert lfu.get(k) == exp_lfu
