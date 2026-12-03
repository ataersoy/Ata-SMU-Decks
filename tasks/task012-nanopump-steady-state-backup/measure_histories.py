"""Interface positions, liquid inventory and wall temperatures against time, from the stored runs.

    python3.10 measure_histories.py [rate ...]      (default: 15)

For each heating/cooling rate (nW) it reads the two runs that make one continuous simulation: the first
50 ns after heating starts (5 fs step, a frame every 250 ps) and the 20 ns data acquisition that restarts
from its last state (1 fs step, a frame every 50 ps). The run folders are only read. The script stops if
the restart file that ends the first run is not the one the second run started from.

Per frame it records, in raw x (Å):
  x_evap   the evaporating meniscus on the channel axis: where the Ar density of the central 20 Å of the
           channel, smoothed with a 4 Å Gaussian, crosses the middle of the liquid and vapor densities
  x_cond   the condensing interface: the same crossing for the whole cross-section beyond the cooled end
  n_liq    Ar atoms in the largest cluster at a 5.1075 Å cutoff, the criterion of the dissertation's domain
           figure and of the movies
  per_A    Ar atoms per Å of x in the liquid, inside the channel (330-440 Å) and beyond it (475-505 Å); with
           the net flow rate it gives how fast an interface would move if no liquid flowed back
The wall temperatures come from the thermo output of the two logs.

Writes results/histories_<rate>nW.csv, results/walls_<rate>nW.csv and results/summary_<rate>nW.json.
"""

import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

RUNS = Path("/work/projects/abeskok/SMUNano/ataersoy_storage/aersoy/Paper1/Revision_4")
CASES = {  # rate (nW): (run to steady state, data acquisition)
    0: ("Batch_10/run_289064", "Batch_11/run_289976"),  # the EMD case
    3: ("Batch_10/run_289065", "Batch_11/run_289977"),
    6: ("Batch_10/run_289066", "Batch_11/run_289978"),
    9: ("Batch_10/run_289067", "Batch_11/run_289979"),
    12: ("Batch_2/run_284442", "Batch_5/run_286741"),
    13: ("Batch_2/run_349793", "Batch_5/run_349884"),
    14: ("Batch_2/run_349794", "Batch_5/run_349885"),
    15: ("Batch_2/run_284443", "Batch_5/run_286742"),
    16: ("Batch_2/run_349795", "Batch_5/run_349886"),
    17: ("Batch_2/run_349796", "Batch_5/run_349887"),
    18: ("Batch_2/run_284444", "Batch_5/run_286743"),
}
OUT = Path(__file__).resolve().parent / "results"

BOX = np.array([1258.4, 92.121, 39.201])  # Å, periodic
CHANNEL = (7.36, 84.76)  # y of the inner wall faces (Å), from the run input
WALL_X = (156.30, 470.90)
CUTOFF = 5.1075  # Å
BIN, SMOOTH = 1.0, 4.0  # Å
T_HEAT, T_SAMPLE = 50.0, 20.0  # ns
LIQUID_IN, LIQUID_OUT = (330.0, 440.0), (475.0, 505.0)  # x (Å) inside the liquid, in and beyond the channel


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frames(path):
    """(timestep, Ar positions) of every frame of a LAMMPS xyz dump."""
    with path.open() as handle:
        while True:
            head = handle.readline()
            if not head:
                return
            n = int(head)
            step = int(handle.readline().split("Timestep:")[1])
            block = np.fromstring("".join(handle.readline() for _ in range(n)), sep=" ").reshape(n, 4)
            yield step, block[block[:, 0] == 1, 1:]


def crossing(x, lo, hi, area, liquid_at, vapor_at, rising):
    """Where the smoothed density of the atoms at x (within lo..hi) crosses its mid value."""
    edges = np.arange(lo, hi + BIN, BIN)
    centres = (edges[:-1] + edges[1:]) / 2
    density = np.histogram(x, edges)[0] / (BIN * area)
    liquid = density[(centres > liquid_at[0]) & (centres < liquid_at[1])].mean()
    vapor = density[(centres > vapor_at[0]) & (centres < vapor_at[1])].mean()
    middle = (liquid + vapor) / 2
    smooth = gaussian_filter1d(density, SMOOTH / BIN, mode="nearest")
    above = smooth > middle
    if rising:  # the liquid lies at larger x: the last bin below the mid value
        i = np.flatnonzero(~above & (centres < liquid_at[0]))[-1]
    else:  # the liquid lies at smaller x: the last bin above it
        i = np.flatnonzero(above)[-1]
    d0, d1 = smooth[i], smooth[i + 1]
    return centres[i] + BIN * (middle - d0) / (d1 - d0), liquid, vapor


def liquid_count(pos):
    tree = cKDTree(np.mod(pos, BOX), boxsize=BOX)
    pairs = tree.query_pairs(CUTOFF, output_type="ndarray")
    n = len(pos)
    graph = coo_matrix((np.ones(len(pairs), dtype=np.int8), (pairs[:, 0], pairs[:, 1])), shape=(n, n))
    return int(np.bincount(connected_components(graph, directed=False)[1]).max())


def thermo(log, dt_fs, t0):
    """(time ns, hot wall K, cold wall K) rows of a LAMMPS log."""
    rows, reading = [], False
    for line in log.read_text(errors="replace").splitlines():
        if line.split()[:2] == ["CPU", "Step"]:
            reading, names = True, line.split()
            continue
        if reading:
            values = line.split()
            if line.startswith("Loop time"):
                reading = False
            elif len(values) == len(names):
                try:
                    r = dict(zip(names, map(float, values)))
                except ValueError:
                    continue
                rows.append((r["Step"], r["c_hotwall_temp"], r["c_coldwall_temp"], r["TotEng"]))
    rows = np.array(rows)
    rows[:, 0] = t0 + (rows[:, 0] - rows[0, 0]) * dt_fs * 1e-6
    return rows


def drift(t, y):
    """Slope of a straight-line fit (per ns)."""
    return float(np.polyfit(t, y, 1)[0])


def blocks(t, y, width=1.0):
    k = ((t - t.min()) / width).astype(int)
    k = np.minimum(k, int(round((t.max() - t.min()) / width)) - 1)
    return np.array([y[k == i].mean() for i in range(k.max() + 1)])


def measure(rate):
    first, second = (RUNS / name for name in CASES[rate])
    last = sorted(first.glob("NEMD_argon.restart.*"), key=lambda p: int(p.suffix[1:]))[-1]
    if sha(last) != sha(second / last.name):
        raise SystemExit(f"{rate} nW: {second} does not restart from the end of {first}")
    area_mid, area_full = 20.0 * BOX[2], BOX[1] * BOX[2]
    y_mid = sum(CHANNEL) / 2
    rows = []
    for stage, run, dt, t0 in (("heating", first, 5.0, 0.0), ("sampling", second, 1.0, T_HEAT)):
        start = None
        for step, pos in frames(run / "NEMD_argon.xyz"):
            start = step if start is None else start
            t = t0 + (step - start) * dt * 1e-6
            x = np.mod(pos[:, 0], BOX[0])
            mid = np.abs(np.mod(pos[:, 1], BOX[1]) - y_mid) < 10.0
            x_evap, *_ = crossing(x[mid], 20.0, 440.0, area_mid, LIQUID_IN, (20.0, 80.0), True)
            x_cond, *_ = crossing(x, 480.0, 1100.0, area_full, LIQUID_OUT, (800.0, 1100.0), False)
            per_a = [((x >= lo) & (x < hi)).sum() / (hi - lo) for lo, hi in (LIQUID_IN, LIQUID_OUT)]
            rows.append((stage, step, t, x_evap, x_cond, liquid_count(pos), *per_a))
    OUT.mkdir(exist_ok=True)
    with (OUT / f"histories_{rate}nW.csv").open("w", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(["stage", "timestep", "t_ns", "x_evap_A", "x_cond_A", "n_liquid", "per_A_channel", "per_A_beyond"])
        w.writerows((s, k, f"{t:.3f}", f"{a:.2f}", f"{b:.2f}", n, f"{p:.3f}", f"{q:.3f}") for s, k, t, a, b, n, p, q in rows)

    walls = np.vstack([thermo(first / "log.lammps", 5.0, 0.0), thermo(second / "log.lammps", 1.0, T_HEAT)[1:]])
    with (OUT / f"walls_{rate}nW.csv").open("w", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(["t_ns", "hot_wall_K", "cold_wall_K", "total_energy_eV"])
        w.writerows((f"{a:.4f}", f"{b:.3f}", f"{c:.3f}", f"{e:.3f}") for a, b, c, e in walls)

    s = np.array([row[2:] for row in rows if row[0] == "sampling"])
    summary = {"rate_nW": rate, "runs": list(CASES[rate]), "restart_sha256": sha(last), "sampling_frames": len(s)}
    for j, name in ((1, "x_evap_A"), (2, "x_cond_A"), (3, "n_liquid"), (4, "per_A_channel"), (5, "per_A_beyond")):
        b = blocks(s[:, 0], s[:, j])
        summary[name] = {
            "mean": float(s[:, j].mean()), "std_frames": float(s[:, j].std(ddof=1)), "std_1ns_blocks": float(b.std(ddof=1)),
            "min": float(s[:, j].min()), "max": float(s[:, j].max()), "drift_per_ns": drift(s[:, 0], s[:, j]),
            "first_5ns": float(s[s[:, 0] < T_HEAT + 5, j].mean()), "last_5ns": float(s[s[:, 0] > T_HEAT + 15, j].mean()),
        }
    sampled = walls[walls[:, 0] > T_HEAT]
    for j, name in ((1, "hot_wall_K"), (2, "cold_wall_K"), (3, "total_energy_eV")):
        summary[name] = {"mean": float(sampled[:, j].mean()), "std": float(sampled[:, j].std(ddof=1)), "drift_per_ns": drift(sampled[:, 0], sampled[:, j])}
    (OUT / f"summary_{rate}nW.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    for rate in [int(a) for a in sys.argv[1:]] or [15]:
        measure(rate)
