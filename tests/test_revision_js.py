"""The scheduling rules of the revision tracker (docs/assets/revision.js), run under Node."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = r"""
const R = require(process.argv[1]);
const out = {};
let it = R.newItem("p", "704", "2026-12-30");
out.new_due = it.due;
const dues = [];
let day = it.due;
for (let i = 0; i < 9; i++) { it = R.review(it, true, day); dues.push(it.due); day = it.due; }
out.ladder_dues = dues;
out.levels_cap = it.level;
let failed = R.review(it, false, "2027-06-01");
out.fail = [failed.level, failed.due, failed.log[failed.log.length - 1][1]];
out.buckets = [0, 1, 2, 3, 6].map((level) => R.bucket({ level }));
const state = { items: {
  a: { kind: "p", ref: "1", level: 0, due: "2027-01-02", log: [["2027-01-01", "new"]] },
  b: { kind: "p", ref: "2", level: 4, due: "2027-01-05", log: [["2026-12-01", "ok"]] },
  c: { kind: "t", ref: "x", level: 1, due: "2026-12-31", log: [["2026-12-28", "ok"]] },
} };
out.due_on_jan2 = R.dueItems(state, "2027-01-02").map((x) => x.key);
const other = { items: {
  a: { kind: "p", ref: "1", level: 1, due: "2027-01-05", log: [["2027-01-01", "new"], ["2027-01-02", "ok"]] },
  b: { kind: "p", ref: "2", level: 0, due: "2026-11-02", log: [["2026-11-01", "new"]] },
  d: { kind: "p", ref: "9", level: 0, due: "2027-01-03", log: [["2027-01-02", "new"]] },
} };
const merged = R.merge(state, other).items;
out.merged = Object.keys(merged).sort().map((k) => [k, merged[k].level]);
out.add_days = [R.addDays("2026-12-31", 1), R.addDays("2028-02-28", 1), R.addDays("2027-03-27", 2)];
out.valid = [R.isValidState(state), R.isValidState({ items: { a: { level: "x" } } }), R.isValidState(null)];
console.log(JSON.stringify(out));
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js is not installed")
def test_revision_schedule_rules():
    res = subprocess.run(["node", "-e", SCRIPT, str(ROOT / "docs" / "assets" / "revision.js")],
                         capture_output=True, text=True, check=True)
    out = json.loads(res.stdout)
    assert out["new_due"] == "2026-12-31"  # a new item comes back the next day
    # gaps 3, 7, 14, 30, 60, 120, then it stays at 120 days
    assert out["ladder_dues"] == ["2027-01-03", "2027-01-10", "2027-01-24", "2027-02-23", "2027-04-24",
                                  "2027-08-22", "2027-12-20", "2028-04-18", "2028-08-16"]
    assert out["levels_cap"] == 6
    assert out["fail"] == [0, "2027-06-02", "help"]  # needing help sends it back to tomorrow
    assert out["buckets"] == ["sabqi", "sabqi", "sabqi", "manzil", "manzil"]
    assert out["due_on_jan2"] == ["c", "a"]  # oldest due first; b is not due yet
    assert out["merged"] == [["a", 1], ["b", 4], ["c", 1], ["d", 0]]  # newer review wins; nothing is lost
    assert out["add_days"] == ["2027-01-01", "2028-02-29", "2027-03-29"]
    assert out["valid"] == [True, False, False]
