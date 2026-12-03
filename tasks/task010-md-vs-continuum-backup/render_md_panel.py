"""Render the MD panel: the condensing end of the channel at 15 nW, atoms shaded by local density.

    export QT_QPA_PLATFORM=offscreen LD_LIBRARY_PATH=$HOME/.local/share/defense-deck/lib
    python3.10 render_md_panel.py

Uses movies/render.py and movies/style.py unchanged: the same run, frame (400, the last of the data
acquisition) and density shading as the deck's other MD pictures. Writes figures/md_window.png (atoms
only) and figures/md_window.json: the window (raw x, Å), the frame, and the liquid, vapor and
half-density position measured from the run's stored frames, which plot_panels.py uses to place the
sharp interface of the continuum panel.
"""

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "movies"))
import render  # noqa: E402
import style  # noqa: E402
from ovito.vis import TachyonRenderer  # noqa: E402

CASE, FRAME = "15nW", 400
X0, X1 = 405.0, 727.0  # raw x (Å): the end of the cooled wall, the liquid, the interface, the vapor
WIDTH_PX = 2400
PROFILE_FRAMES = range(201, 401, 10)  # 20 frames of the last 10 ns
BIN = 2.0  # Å


def half_density(pipe):
    """Ar number density along x, averaged over y, z and PROFILE_FRAMES; where it crosses the mid value."""
    edges = np.arange(500.0, X1 + BIN, BIN)  # beyond the wall end, so the whole cross-section is fluid
    total = np.zeros(len(edges) - 1)
    for frame in PROFILE_FRAMES:
        data = pipe.source.compute(frame)
        x = np.asarray(data.particles.positions)[np.asarray(data.particles.particle_types) == 1, 0]
        total += np.histogram(x, edges)[0]
    density = total / len(PROFILE_FRAMES) / (BIN * style.BOX[1] * style.BOX[2])
    centres = (edges[:-1] + edges[1:]) / 2
    liquid = density[(centres > 530) & (centres < 580)].mean()
    vapor = density[centres > 680].mean()
    middle = (liquid + vapor) / 2
    last = np.flatnonzero(density > middle)[-1]
    position = np.interp(-middle, -density[last:last + 2], centres[last:last + 2])
    return float(position), float(liquid), float(vapor)


def main():
    pipe = render.pipeline(CASE, "cond-density")
    position, liquid, vapor = half_density(pipe)
    pipe.add_to_scene()
    size = (WIDTH_PX, round(WIDTH_PX * style.BOX[1] / (X1 - X0)))
    vp, px_per_A = render.ortho(X0, X1, 0, style.BOX[1], size)
    out = HERE / "figures" / "md_window.png"
    vp.render_image(
        size=size, filename=str(out), background=style.BACKGROUND, frame=FRAME,
        renderer=TachyonRenderer(ambient_occlusion=True, shadows=False, antialiasing_samples=12),
    )
    step, ps = render.timestep_of(CASE, FRAME)
    kind = np.asarray(pipe.compute(FRAME).particles.particle_types)
    record = {
        "case": CASE, "frame": FRAME, "timestep": step, "time_ps": ps, "window_x_A": [X0, X1], "size_px": size, "px_per_A": px_per_A,
        "n_ar": int((kind == 1).sum()), "n_pt": int((kind == 2).sum()),
        "half_density_x_A": position, "n_liquid_per_A3": liquid, "n_vapor_per_A3": vapor,
    }
    (HERE / "figures" / "md_window.json").write_text(json.dumps(record, indent=1) + "\n")
    print(record)


if __name__ == "__main__":
    main()
