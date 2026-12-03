"""Net Ar flow rate along the whole loop at one heating/cooling rate, from the stored velocity profiles.

    python3.10 measure_flow.py [rate]      (default: 15)

The data acquisition run wrote, every 0.1 ns, the number of Ar atoms and their mean velocity in bins of x
and y (fix ave/chunk, one sample per ps). Summed over y, count times velocity divided by the bin width is
the net number of atoms that pass position x per unit time, in the liquid and in the vapor alike. At
steady state it is the same everywhere. Reads the run folder only. Writes results/flow_<rate>nW.csv (mean
over the 20 ns and its standard error from 1 ns blocks, in 20 Å slabs) and results/flow_<rate>nW.json.
"""

import csv
import json
import sys

import numpy as np

from measure_histories import CASES, OUT, RUNS, T_SAMPLE

SLAB = 20.0  # Å
REGIONS = {"liquid in the channel": (300.0, 460.0), "vapor": (700.0, 1240.0)}


def flow(path):
    """Net flow (atoms/ns) per time block and x bin, and the x of the bins."""
    out, xs = [], None
    with path.open() as handle:
        for _ in range(3):
            handle.readline()
        while True:
            head = handle.readline().split()
            if not head:
                break
            n = int(head[1])
            block = np.fromstring("".join(handle.readline() for _ in range(n)), sep=" ").reshape(n, -1)
            x, count, vx = block[:, 1], block[:, 3], block[:, 4]
            if xs is None:
                xs = np.unique(x)
            out.append(np.bincount(np.searchsorted(xs, x), weights=count * vx, minlength=len(xs)))
    width = np.diff(xs).mean()
    return xs, np.array(out) / width * 1000.0


def main(rate):
    xs, f = flow(RUNS / CASES[rate][1] / "vel_nemd_01_sig.profile")
    per_ns = int(round(len(f) / T_SAMPLE))
    ns = f[: per_ns * int(T_SAMPLE)].reshape(int(T_SAMPLE), per_ns, -1).mean(axis=1)

    def stats(lo, hi):
        b = ns[:, (xs >= lo) & (xs < hi)].mean(axis=1)
        return float(b.mean()), float(b.std(ddof=1) / np.sqrt(len(b)))

    edges = np.arange(0.0, xs.max(), SLAB)
    with (OUT / f"flow_{rate}nW.csv").open("w", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(["x_mid_A", "flow_atoms_per_ns", "standard_error"])
        for a in edges:
            m, e = stats(a, a + SLAB)
            w.writerow([f"{a + SLAB / 2:.1f}", f"{m:.1f}", f"{e:.1f}"])
    record = {"rate_nW": rate, "blocks": len(f), "bins": len(xs), "whole loop": stats(0.0, 1e9)}
    record.update({name: stats(*lim) for name, lim in REGIONS.items()})
    (OUT / f"flow_{rate}nW.json").write_text(json.dumps(record, indent=1) + "\n")
    print(json.dumps(record, indent=1))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 15)
