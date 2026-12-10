"""Lesson 34.2 worked problems: geometry basics."""
import itertools
import math
from collections import Counter, defaultdict
from fractions import Fraction

from dsa.worked import lc


# --8<-- [start:cross]
def cross(o: list[int], a: list[int], b: list[int]) -> int:
    """Cross product of the vectors o->a and o->b: positive if b is to the left of o->a (anticlockwise turn),
    negative if to the right, 0 if o, a and b are on one line. Integers only, so no rounding errors."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
# --8<-- [end:cross]


# --8<-- [start:lc1232]
def check_straight_line(coordinates: list[list[int]]) -> bool:
    first, second = coordinates[0], coordinates[1]
    return all(cross(first, second, p) == 0 for p in coordinates[2:])
# --8<-- [end:lc1232]


def _line_brute(coordinates):
    (x0, y0), (x1, y1) = coordinates[0], coordinates[1]
    if x0 == x1:
        return all(x == x0 for x, _ in coordinates)
    slope = Fraction(y1 - y0, x1 - x0)
    return all(y - y0 == slope * (x - x0) for x, y in coordinates)


def _gen_line(rng):
    if rng.random() < 0.5:                      # points on a random line half of the time
        x0, y0, dx, dy = (rng.randint(-5, 5) for _ in range(4))
        dx, dy = (dx, dy) if (dx, dy) != (0, 0) else (1, 0)
        ts = rng.sample(range(-6, 7), rng.randint(2, 6))
        return {"coordinates": [[x0 + t * dx, y0 + t * dy] for t in ts]}
    pts = rng.sample([[x, y] for x in range(-3, 4) for y in range(-3, 4)], rng.randint(2, 6))
    return {"coordinates": pts}


lc(1232, brute=_line_brute, gen=_gen_line)(check_straight_line)


# --8<-- [start:lc836]
def is_rectangle_overlap(rec1: list[int], rec2: list[int]) -> bool:
    ax1, ay1, ax2, ay2 = rec1
    bx1, by1, bx2, by2 = rec2
    # Overlap with positive area needs overlap on the x axis AND on the y axis.
    # Touching edges (equality) give zero area, so the tests are strict.
    return max(ax1, bx1) < min(ax2, bx2) and max(ay1, by1) < min(ay2, by2)
# --8<-- [end:lc836]


def _cells(rect):
    x1, y1, x2, y2 = rect
    return {(x, y) for x in range(x1, x2) for y in range(y1, y2)}   # unit squares covered


def _gen_rect(rng):
    x1, y1 = rng.randint(-4, 4), rng.randint(-4, 4)
    return [x1, y1, x1 + rng.randint(1, 5), y1 + rng.randint(1, 5)]


lc(836, brute=lambda rec1, rec2: bool(_cells(rec1) & _cells(rec2)),
   gen=lambda rng: {"rec1": _gen_rect(rng), "rec2": _gen_rect(rng)})(is_rectangle_overlap)


# --8<-- [start:lc223]
def compute_area(ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)
    width = max(0, min(ax2, bx2) - max(ax1, bx1))     # the overlap is itself a rectangle (maybe empty)
    height = max(0, min(ay2, by2) - max(ay1, by1))
    return area_a + area_b - width * height           # counted twice, so subtract once
# --8<-- [end:lc223]


def _gen_two_rects(rng):
    a, b = _gen_rect(rng), _gen_rect(rng)
    return dict(zip(["ax1", "ay1", "ax2", "ay2", "bx1", "by1", "bx2", "by2"], a + b))


lc(223, brute=lambda ax1, ay1, ax2, ay2, bx1, by1, bx2, by2:
   len(_cells([ax1, ay1, ax2, ay2]) | _cells([bx1, by1, bx2, by2])), gen=_gen_two_rects)(compute_area)


# --8<-- [start:lc593]
def valid_square(p1: list[int], p2: list[int], p3: list[int], p4: list[int]) -> bool:
    def dist2(a, b):                                   # squared distance: stays an integer
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    d = sorted(dist2(a, b) for a, b in itertools.combinations([p1, p2, p3, p4], 2))
    # a square has 4 equal positive sides and 2 equal diagonals, each diagonal^2 = 2 * side^2
    return d[0] > 0 and d[0] == d[1] == d[2] == d[3] and d[4] == d[5] == 2 * d[0]
# --8<-- [end:lc593]


def _square_brute(p1, p2, p3, p4):
    for a, b, c, e in itertools.permutations([p1, p2, p3, p4]):     # try every order around the shape
        v = [(b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1]), (e[0] - c[0], e[1] - c[1]), (a[0] - e[0], a[1] - e[1])]
        lens = {x * x + y * y for x, y in v}
        right_angles = all(v[i][0] * v[i + 1][0] + v[i][1] * v[i + 1][1] == 0 for i in range(3))
        if len(lens) == 1 and 0 not in lens and right_angles:
            return True
    return False


def _gen_square(rng):
    if rng.random() < 0.5:                             # a real (possibly tilted) square, shuffled
        x, y, dx, dy = (rng.randint(-4, 4) for _ in range(4))
        pts = [[x, y], [x + dx, y + dy], [x + dx - dy, y + dy + dx], [x - dy, y + dx]]
        if rng.random() < 0.3:
            pts[rng.randrange(4)][rng.randrange(2)] += 1   # nearly a square
        rng.shuffle(pts)
    else:
        pts = [[rng.randint(0, 3), rng.randint(0, 3)] for _ in range(4)]
    return dict(zip(["p1", "p2", "p3", "p4"], pts))


lc(593, brute=_square_brute, gen=_gen_square)(valid_square)


# --8<-- [start:lc2013]
class DetectSquares:
    def __init__(self) -> None:
        self.count_at = Counter()                      # (x, y) -> how many copies of that point
        self.on_column = defaultdict(Counter)          # x -> Counter of y values seen at that x

    def add(self, point: list[int]) -> None:
        x, y = point
        self.count_at[(x, y)] += 1
        self.on_column[x][y] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        total = 0
        for y2, k in self.on_column[x].items():        # a point straight above or below fixes the side length
            side = y2 - y
            if side == 0:
                continue                               # zero area doesn't count
            for x2 in (x - side, x + side):            # the square can be on either side of that column
                total += k * self.count_at[(x2, y)] * self.count_at[(x2, y2)]
        return total
# --8<-- [end:lc2013]


class _SquaresBrute:
    def __init__(self):
        self.points = []

    def add(self, point):
        self.points.append(tuple(point))

    def count(self, point):
        x, y = point
        total = 0
        for a, b, c in itertools.permutations(range(len(self.points)), 3):
            pa, pb, pc = self.points[a], self.points[b], self.points[c]
            # query and pa share a column, query and pb share a row, pc is the far corner
            if pa[0] == x and pb[1] == y and pc == (pb[0], pa[1]) and pa[1] != y and abs(pa[1] - y) == abs(pb[0] - x):
                total += 1
        return total


def _gen_squares(rng):
    ops, args = ["DetectSquares"], [[]]
    for _ in range(rng.randint(1, 14)):
        ops.append(rng.choice(["add", "add", "count"]))
        args.append([[rng.randint(0, 3), rng.randint(0, 3)]])
    return ops, args


lc(2013, compare="design", brute=_SquaresBrute, gen=_gen_squares)(DetectSquares)


# --8<-- [start:lc149]
def max_points(points: list[list[int]]) -> int:
    best = 1
    for i, (x1, y1) in enumerate(points):
        directions = Counter()
        for x2, y2 in points[i + 1:]:
            dx, dy = x2 - x1, y2 - y1
            g = math.gcd(dx, dy)                       # points are distinct, so g > 0
            dx, dy = dx // g, dy // g
            if dx < 0 or (dx == 0 and dy < 0):         # (2, 1) and (-2, -1) are the same line
                dx, dy = -dx, -dy
            directions[(dx, dy)] += 1
        if directions:
            best = max(best, 1 + max(directions.values()))
    return best
# --8<-- [end:lc149]


def _max_points_brute(points):
    if len(points) < 3:
        return len(points)
    return max(sum(cross(a, b, p) == 0 for p in points) for a, b in itertools.combinations(points, 2))


lc(149, brute=_max_points_brute,
   gen=lambda rng: {"points": rng.sample([[x, y] for x in range(-3, 4) for y in range(-3, 4)], rng.randint(1, 9))}
   )(max_points)
