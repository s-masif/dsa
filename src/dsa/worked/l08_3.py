"""Lesson 8.3 worked problems: difference arrays."""
from dsa.worked import lc


def _bookings_brute(bookings, n):
    seats = [0] * n
    for first, last, count in bookings:
        for flight in range(first, last + 1):
            seats[flight - 1] += count
    return seats


# --8<-- [start:lc1109]
def corp_flight_bookings(bookings: list[list[int]], n: int) -> list[int]:
    diff = [0] * (n + 1)
    for first, last, seats in bookings:     # flights are numbered from 1
        diff[first - 1] += seats            # the extra seats start at flight `first`
        diff[last] -= seats                 # and stop after flight `last` (index last - 1)
    answer, running = [], 0
    for i in range(n):
        running += diff[i]
        answer.append(running)
    return answer
# --8<-- [end:lc1109]


def _gen_bookings(rng):
    n = rng.randint(1, 8)
    bookings = []
    for _ in range(rng.randint(1, 6)):
        first = rng.randint(1, n)
        bookings.append([first, rng.randint(first, n), rng.randint(1, 9)])
    return {"bookings": bookings, "n": n}


lc(1109, brute=_bookings_brute, gen=_gen_bookings)(corp_flight_bookings)


def _car_brute(trips, capacity):
    end = max(t[2] for t in trips)
    return all(sum(p for p, a, b in trips if a <= km < b) <= capacity for km in range(end + 1))


# --8<-- [start:lc1094]
def car_pooling(trips: list[list[int]], capacity: int) -> bool:
    last = max(to for _, _, to in trips)
    diff = [0] * (last + 1)
    for people, start, to in trips:
        diff[start] += people     # they get in at `start`
        diff[to] -= people        # and get out at `to`, before anyone gets in there
    in_car = 0
    for change in diff:
        in_car += change
        if in_car > capacity:
            return False
    return True
# --8<-- [end:lc1094]


def _gen_trips(rng):
    trips = []
    for _ in range(rng.randint(1, 5)):
        a = rng.randint(0, 8)
        trips.append([rng.randint(1, 5), a, rng.randint(a + 1, 10)])
    return {"trips": trips, "capacity": rng.randint(1, 10)}


lc(1094, brute=_car_brute, gen=_gen_trips)(car_pooling)
