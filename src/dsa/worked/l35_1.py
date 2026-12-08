"""Lesson 35.1 worked problems: design problems."""
import random

from dsa.u30_extended import LFUCache, LRUCache
from dsa.worked import lc


class _LRUBrute:
    def __init__(self, capacity):
        self.cap, self.items = capacity, []          # [key, value], least recent first

    def get(self, key):
        for i, (k, v) in enumerate(self.items):
            if k == key:
                self.items.append(self.items.pop(i))
                return v
        return -1

    def put(self, key, value):
        for i, (k, _) in enumerate(self.items):
            if k == key:
                self.items.pop(i)
                break
        else:
            if len(self.items) == self.cap:
                self.items.pop(0)
        self.items.append([key, value])


class _LFUBrute:
    def __init__(self, capacity):
        self.cap, self.data, self.clock = capacity, {}, 0   # key -> [value, uses, last use time]

    def get(self, key):
        if key not in self.data:
            return -1
        self.clock += 1
        self.data[key][1] += 1
        self.data[key][2] = self.clock
        return self.data[key][0]

    def put(self, key, value):
        self.clock += 1
        if key in self.data:
            self.data[key][0] = value
            self.data[key][1] += 1
            self.data[key][2] = self.clock
            return
        if self.cap == 0:
            return
        if len(self.data) == self.cap:
            victim = min(self.data, key=lambda k: (self.data[k][1], self.data[k][2]))
            del self.data[victim]
        self.data[key] = [value, 1, self.clock]


def _gen_cache_ops(rng, name):
    ops, args = [name], [[rng.randint(1, 3)]]
    for _ in range(rng.randint(1, 20)):
        if rng.random() < 0.5:
            ops.append("get")
            args.append([rng.randint(1, 5)])
        else:
            ops.append("put")
            args.append([rng.randint(1, 5), rng.randint(1, 9)])
    return ops, args


lc(146, compare="design", brute=_LRUBrute, gen=lambda rng: _gen_cache_ops(rng, "LRUCache"))(LRUCache)
lc(460, compare="design", brute=_LFUBrute, gen=lambda rng: _gen_cache_ops(rng, "LFUCache"))(LFUCache)


# --8<-- [start:lc706]
class MyHashMap:
    def __init__(self) -> None:
        self.buckets = [[] for _ in range(1024)]   # separate chaining, as in lesson 5.1

    def _bucket(self, key: int) -> list:
        return self.buckets[key % len(self.buckets)]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value                    # existing key: overwrite
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = bucket[-1]             # swap with the last pair and pop: O(1) removal
                bucket.pop()
                return
# --8<-- [end:lc706]


class _DictBrute:
    def __init__(self):
        self.d = {}

    def put(self, key, value):
        self.d[key] = value

    def get(self, key):
        return self.d.get(key, -1)

    def remove(self, key):
        self.d.pop(key, None)


def _gen_map_ops(rng):
    ops, args = ["MyHashMap"], [[]]
    for _ in range(rng.randint(1, 25)):
        op = rng.choice(["put", "get", "remove"])
        ops.append(op)
        key = rng.choice([1, 2, 1025, 2049, rng.randint(0, 10**6)])   # 1, 1025, 2049 share a bucket
        args.append([key, rng.randint(0, 9)] if op == "put" else [key])
    return ops, args


lc(706, compare="design", brute=_DictBrute, gen=_gen_map_ops)(MyHashMap)


# --8<-- [start:lc380]
class RandomizedSet:
    def __init__(self, rng=random) -> None:
        self.items = []                            # the values, in a list: random choice by position
        self.where = {}                            # value -> its position in the list
        self.rng = rng

    def insert(self, val: int) -> bool:
        if val in self.where:
            return False
        self.where[val] = len(self.items)
        self.items.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.where:
            return False
        i, last = self.where[val], self.items[-1]
        self.items[i], self.where[last] = last, i  # move the last value into the hole...
        self.items.pop()                           # ...so removing is a pop from the end
        del self.where[val]
        return True

    def get_random(self) -> int:
        return self.rng.choice(self.items)
# --8<-- [end:lc380]


class _SetBrute:
    def __init__(self):
        self.s = set()

    def insert(self, val):
        if val in self.s:
            return False
        self.s.add(val)
        return True

    def remove(self, val):
        if val not in self.s:
            return False
        self.s.remove(val)
        return True


def _gen_set_ops(rng):
    ops, args = ["RandomizedSet"], [[]]
    for _ in range(rng.randint(1, 20)):
        ops.append(rng.choice(["insert", "remove"]))
        args.append([rng.randint(1, 5)])
    return ops, args


lc(380, compare="design", brute=_SetBrute, gen=_gen_set_ops, examples=False,
   note="the statement's examples include random answers; tests/test_lesson_claims.py checks getRandom separately"
   )(RandomizedSet)


# --8<-- [start:lc1396]
class UndergroundSystem:
    def __init__(self) -> None:
        self.inside = {}                           # customer id -> (start station, time)
        self.trips = {}                            # (start, end) -> [total time, number of trips]

    def check_in(self, id: int, stationName: str, t: int) -> None:  # noqa: A002, N803
        self.inside[id] = (stationName, t)

    def check_out(self, id: int, stationName: str, t: int) -> None:  # noqa: A002, N803
        start, t0 = self.inside.pop(id)
        totals = self.trips.setdefault((start, stationName), [0, 0])
        totals[0] += t - t0
        totals[1] += 1

    def get_average_time(self, startStation: str, endStation: str) -> float:  # noqa: N803
        total, count = self.trips[(startStation, endStation)]
        return total / count
# --8<-- [end:lc1396]


class _UndergroundBrute:
    def __init__(self):
        self.events, self.done = {}, []

    def check_in(self, id, stationName, t):  # noqa: A002, N803
        self.events[id] = (stationName, t)

    def check_out(self, id, stationName, t):  # noqa: A002, N803
        s, t0 = self.events.pop(id)
        self.done.append((s, stationName, t - t0))

    def get_average_time(self, startStation, endStation):  # noqa: N803
        times = [d for s, e, d in self.done if (s, e) == (startStation, endStation)]
        return sum(times) / len(times)


def _gen_underground(rng):
    ops, args, inside, t, trips = ["UndergroundSystem"], [[]], {}, 0, set()
    for _ in range(rng.randint(1, 20)):
        t += rng.randint(1, 5)
        choice = rng.random()
        if inside and choice < 0.4:
            cid = rng.choice(list(inside))
            end = rng.choice("ABC")
            ops.append("checkOut")
            args.append([cid, end, t])
            trips.add((inside.pop(cid), end))
        elif trips and choice < 0.6:
            ops.append("getAverageTime")
            args.append(list(rng.choice(sorted(trips))))
        else:
            cid = rng.randint(1, 50)
            if cid in inside:
                continue
            start = rng.choice("ABC")
            inside[cid] = start
            ops.append("checkIn")
            args.append([cid, start, t])
    return ops, args


lc(1396, compare="design", brute=_UndergroundBrute, gen=_gen_underground)(UndergroundSystem)
