"""Write docs/traces/<name>.json from the TRACES registry of every module in src/dsa."""
import importlib
import json
import pkgutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import dsa  # noqa: E402

out = ROOT / "docs" / "traces"
out.mkdir(parents=True, exist_ok=True)
names = set()
for mod in pkgutil.iter_modules(dsa.__path__):
    m = importlib.import_module(f"dsa.{mod.name}")
    for name, make in getattr(m, "TRACES", {}).items():
        if name in names:
            raise SystemExit(f"duplicate trace name {name}")
        names.add(name)
        (out / f"{name}.json").write_text(json.dumps(make(), allow_nan=False), encoding="utf-8")
print(f"wrote {len(names)} traces")
