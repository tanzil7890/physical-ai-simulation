"""Verify the bundled rates against a local copy of SIMPLER metrics.py."""
import argparse
import ast
from decimal import Decimal
from pathlib import Path
from study import read_rates


def extract(path):
    tables = {}
    for entry in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(entry, ast.Assign) and isinstance(entry.targets[0], ast.Name):
            name = entry.targets[0].id
            if name in {"SIMPLER_PERF", "REAL_PERF"}:
                tables[name] = ast.literal_eval(entry.value)
    sim, real = tables["SIMPLER_PERF"], tables["REAL_PERF"]
    if sim.keys() != real.keys():
        raise ValueError("Task lists differ")
    dataset = {}
    for label, values in sim.items():
        if values.keys() != real[label].keys():
            raise ValueError("Policy lists differ for " + label)
        robot = next(r for r in ("google_robot", "widowx") if label.startswith(r + "_"))
        task = label[len(robot) + 1:]
        dataset[robot, task] = {
            p: (Decimal(str(s)), Decimal(str(real[label][p]))) for p, s in values.items()
        }
    return dataset


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('source', type=Path)
    data = extract(args.parse_args().source)
    if data != read_rates():
        raise SystemExit("Bundled data differs from the supplied source")
    print(f"Verified {sum(map(len, data.values()))} pairs across {len(data)} tasks.")
