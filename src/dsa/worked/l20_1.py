"""Lesson 20.1 worked problems: tries."""
import itertools
from bisect import bisect_left

from dsa.u19_heaps import Trie
from dsa.worked import lc


class _WordsBrute:
    def __init__(self):
        self.words = set()

    def insert(self, word):
        self.words.add(word)

    def search(self, word):
        return word in self.words

    def starts_with(self, prefix):
        return any(w.startswith(prefix) for w in self.words)


def _gen_trie_ops(rng):
    ops, args = ["Trie"], [[]]
    for _ in range(rng.randint(1, 15)):
        ops.append(rng.choice(["insert", "search", "startsWith"]))
        args.append(["".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))])
    return ops, args


lc(208, compare="design", brute=_WordsBrute, gen=_gen_trie_ops)(Trie)


# --8<-- [start:lc1268]
def suggested_products(products: list[str], searchWord: str) -> list[list[str]]:  # noqa: N803
    root = {}
    for word in sorted(products):            # insert in sorted order, so each node's list is already sorted
        node = root
        for ch in word:
            node = node.setdefault(ch, {"#": []})
            if len(node["#"]) < 3:
                node["#"].append(word)       # the first three words through this node are its suggestions
    out, node = [], root
    for ch in searchWord:
        node = node.get(ch) if node else None   # once a prefix is missing, every longer one is missing too
        out.append(node["#"] if node else [])
    return out
# --8<-- [end:lc1268]


def _suggest_brute(products, searchWord):  # noqa: N803
    s = sorted(products)
    out = []
    for i in range(1, len(searchWord) + 1):
        prefix = searchWord[:i]
        start = bisect_left(s, prefix)
        out.append([w for w in s[start:start + 3] if w.startswith(prefix)])
    return out


lc(1268, brute=_suggest_brute,
   gen=lambda rng: {"products": ["".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))
                                 for _ in range(rng.randint(1, 8))],
                    "searchWord": "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))})(suggested_products)


# --8<-- [start:lc211]
class WordDictionary:
    def __init__(self) -> None:
        self.root = {}

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        def match(node: dict, i: int) -> bool:
            if i == len(word):
                return "$" in node
            ch = word[i]
            if ch == ".":                     # a wildcard: try every child
                return any(match(child, i + 1) for key, child in node.items() if key != "$")
            return ch in node and match(node[ch], i + 1)
        return match(self.root, 0)
# --8<-- [end:lc211]


class _DictBrute:
    def __init__(self):
        self.words = []

    def add_word(self, word):
        self.words.append(word)

    def search(self, word):
        return any(len(w) == len(word) and all(p in (".", c) for p, c in zip(word, w)) for w in self.words)


def _gen_dict_ops(rng):
    ops, args = ["WordDictionary"], [[]]
    for _ in range(rng.randint(1, 15)):
        if rng.random() < 0.5:
            ops.append("addWord")
            args.append(["".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))])
        else:
            ops.append("search")
            args.append(["".join(rng.choice("ab.") for _ in range(rng.randint(1, 3)))])
    return ops, args


lc(211, compare="design", brute=_DictBrute, gen=_gen_dict_ops)(WordDictionary)


# --8<-- [start:lc212]
def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w                         # store the whole word at its end node
    rows, cols, found = len(board), len(board[0]), []

    def walk(r: int, c: int, parent: dict) -> None:
        ch = board[r][c]
        node = parent[ch]
        if "$" in node:
            found.append(node.pop("$"))       # report each word once
        board[r][c] = "#"                     # mark the cell as used on this path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                walk(nr, nc, node)            # only continue along letters that start some word
        board[r][c] = ch                      # undo the mark
        if not node:
            parent.pop(ch)                    # prune: nothing left to find below this node

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in root:
                walk(r, c, root)
    return found
# --8<-- [end:lc212]


def _words_brute(board, words):
    rows, cols = len(board), len(board[0])
    cells = [(r, c) for r in range(rows) for c in range(cols)]

    def traceable(w):
        for path in itertools.permutations(cells, len(w)):
            if all(board[r][c] == ch for (r, c), ch in zip(path, w)) and \
                    all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])):
                return True
        return False
    return [w for w in set(words) if traceable(w)]


lc(212, compare="sorted", brute=_words_brute, trials=120,
   gen=lambda rng: {"board": [[rng.choice("ab") for _ in range(2)] for _ in range(rng.randint(1, 3))],
                    "words": list({"".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
                                   for _ in range(rng.randint(1, 5))})})(find_words)
