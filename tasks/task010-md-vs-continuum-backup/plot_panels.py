"""The two panels of slide 1: one window of the nanochannel as a continuum solver and as MD see it.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_panels.py

Reads figures/md_window.{png,json} (render_md_panel.py) and writes figures/panel_continuum.png and
figures/panel_md.png at their size on the slide, so the label sizes are true. The continuum panel is a
schematic, not a simulation: uniform liquid and vapor on an illustrative mesh, refined towards the wall
and the interface, with the sharp interface at the half-density position measured from the MD run.
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

FIG = Path(__file__).resolve().parent / "figures"
REC = json.loads((FIG / "md_window.json").read_text())
X0, X1 = REC["window_x_A"]
LY = 92.121
X_INT = REC["half_density_x_A"]
WALL_END = 470.90  # raw x (Å), end of the cooled section and of the channel
WALL_T = 7.36  # top of the lower wall (Å); the upper wall starts at 84.76
WALL_B = 84.76

WIDTH = 5.3  # inches, as placed
INK, RED = "#262626", "#CC0035"
LIQUID, VAPOR, WALL, MESH = "#A9C6EA", "#FBE3C8", "#1999A5", "#5B6B86"

plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 14})


def canvas():
    fig = plt.figure(figsize=(WIDTH, WIDTH * LY / (X1 - X0)))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(X0, X1)
    ax.set_ylim(0, LY)
    ax.axis("off")
    return fig, ax


def tag(ax, x, y, text, color=INK, ha="center"):
    ax.text(x, y, text, color=color, ha=ha, va="center", zorder=10,
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.92))


def graded(start, stop, first, ratio, largest):
    """Mesh lines from start to stop, the spacing growing from `first` by `ratio` up to `largest`."""
    lines, step, sign = [start], first, np.sign(stop - start)
    while abs(stop - lines[-1]) > step:
        lines.append(lines[-1] + sign * step)
        step = min(step * ratio, largest)
    return np.array(lines)


def continuum():
    fig, ax = canvas()
    ax.add_patch(Rectangle((X0, 0), X_INT - X0, LY, fc=LIQUID, ec="none"))
    ax.add_patch(Rectangle((X_INT, 0), X1 - X_INT, LY, fc=VAPOR, ec="none"))
    for x in np.concatenate([graded(X_INT, X0, 3.5, 1.3, 14), graded(X_INT, X1, 3.5, 1.3, 14)]):
        ax.plot([x, x], [0, LY], color=MESH, lw=0.7)
    half = graded(WALL_T, LY / 2, 3.5, 1.35, 11)
    for y in np.concatenate([[0, 3.7], half, LY - half, [LY - 3.7, LY]]):
        ax.plot([X0, X1], [y, y], color=MESH, lw=0.7)
    for y0, y1 in ((0, WALL_T), (WALL_B, LY)):
        ax.add_patch(Rectangle((X0, y0), WALL_END - X0, y1 - y0, fc=WALL, ec="none", zorder=5))
    ax.plot([X_INT, X_INT], [0, LY], color=RED, lw=4, zorder=6, solid_capstyle="butt")
    tag(ax, 515, LY / 2, "Liquid")
    tag(ax, 690, LY / 2, "Vapor")
    tag(ax, X_INT - 8, LY * 0.84, "Zero thickness", RED, ha="right")
    fig.savefig(FIG / "panel_continuum.png", dpi=450)


def md():
    fig, ax = canvas()
    ax.imshow(plt.imread(FIG / "md_window.png"), extent=(X0, X1, 0, LY), aspect="auto", interpolation="lanczos")
    tag(ax, 515, LY / 2, "Liquid")
    tag(ax, 690, LY / 2, "Vapor")
    tag(ax, X_INT - 17, LY * 0.84, "Diffuse layer", RED, ha="right")
    fig.savefig(FIG / "panel_md.png", dpi=450)


continuum()
md()
