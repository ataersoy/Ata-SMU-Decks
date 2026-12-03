"""Standalone backup slides: how the MD simulations differ from a continuum solver for the same problem.

    make DECK=backup_md_continuum          (from deck/)

Two Q&A backup slides as a file of their own. Built for tasks/task010-md-vs-continuum-backup, whose README lists
every source. Slide 1 compares the two methods on the dissertation's own nanochannel; its numbers
are the dissertation's (Chapters 2 and 3). Slide 2 is external evidence: Chandra et al. (2021)
solved one argon nanochannel with both methods.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deckbuild.paths import BUILD
from deckbuild.slides import Deck, write_runs

from .defense_parts.common import BLUE, FIG, GREY, INK, LIGHT_BLUE, LIGHT_RED, RED, bullets, caption, cite, label, table

EQ_CONTINUUM = (
    r"\frac{\partial}{\partial t}\left(\rho,\ \rho\mathbf{u},\ \rho e\right) + \nabla\cdot\mathbf{F} = 0,"
    r"\quad \mathbf{q} = -\lambda\nabla T"
)
EQ_NEWTON = r"m_i\,\frac{d^2\mathbf{r}_i}{dt^2} = -\nabla_i\, U(\mathbf{r}_1,\dots,\mathbf{r}_N)"

# The slide-1 grid (inches): row labels, then one column per method.
X_LABEL, W_LABEL = 0.4, 1.5
X_CONT, X_MD, W_COL = 1.95, 7.5, 5.3


def comparison(s, rows, top, heights, size=18):
    """A table without a header row: bold row labels, then a blue and a red tinted column."""
    widths = (X_CONT - X_LABEL, X_MD - X_CONT, X_MD + W_COL - X_MD)
    shape = s.slide.shapes.add_table(
        len(rows), 3, Inches(X_LABEL), Inches(top), Inches(sum(widths)), Inches(sum(heights))
    )
    shape.name = "Comparison table"
    tbl = shape.table
    tbl.first_row = tbl.horz_banding = False
    for c, width in enumerate(widths):
        tbl.columns[c].width = Inches(width)
    for r, (row, height) in enumerate(zip(rows, heights)):
        tbl.rows[r].height = Inches(height)
        for c, text in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            paragraph = cell.text_frame.paragraphs[0]
            paragraph.alignment = PP_ALIGN.LEFT
            write_runs(paragraph, text, size=size, color=INK if c else GREY, bold=None if c else True)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor.from_string(("FFFFFF", LIGHT_BLUE, LIGHT_RED)[c])
    return shape


def methods_slide(deck):
    """B1: the same window of the nanochannel as each method sees it."""
    s = deck.slide(
        "Title Only",
        title="MD computes what a continuum solver must be given",
        notes="""
Short answer: a continuum solver and my MD simulations describe the same nanochannel with different unknowns. The continuum solver computes fields in cells and has to be told how the fluid and the interface behave. MD computes the motion of every atom from the forces between atoms, and the behavior of the fluid and of the interface comes out of it.

The two pictures show the same window: the cooled end of the channel, the liquid beyond it, the condensing interface and the vapor. On the left is an illustrative mesh, not a simulation; on the right are the atoms of my 15 nanowatt run, shaded by local density.

How it works in my case. The inputs are the potentials: Lennard-Jones 12-6 between argon atoms and between argon and platinum, cut off at three sigma, and the embedded atom method for platinum. At every time step, each atom feels the force from its neighbors, and Newton's equation moves it, 5 femtoseconds at a time, and 1 femtosecond during data acquisition. I equilibrate at 110 K, then add heat at one wall section and remove the same amount at the other, run 50 nanoseconds to a steady state, and sample for 20 nanoseconds. No evaporation rate, accommodation coefficient, interface temperature or interface position is imposed.

How I get continuum quantities back. Temperature is the average kinetic energy per atom in a bin, density the mass of the atoms in it, and the energy flux the Irving–Kirkwood average of the per-atom energies, velocities and stresses. Evaporation, condensation and reflection are counted atom by atom. These are averages over atoms and time, so they carry statistical noise.

What the continuum solver does better: it reaches device scale. MD is limited to a box of 126 nanometers and tens of nanoseconds. So I use MD to supply what the continuum model is missing at the interface, not to replace it: the evaporation and condensation coefficients in Study 1, and the resistance matrices in Study 2.

If asked whether the continuum fails in this channel: I do not claim that. The vapor mean free path is 2.6 nanometers. The interface is 1.34 mean free paths thick and the Knudsen layer 1.0 to 2.4, so that is where a continuum description is least secure (my reading); the conductive region beyond relaxes over 4 to 8 mean free paths, which Chapter 4 calls a continuum transport scale.

If asked what MD assumes: classical atoms and pairwise Lennard-Jones argon. The results are as good as the potentials, and they are for argon.

If asked how the heat is applied (from the run input, not in the dissertation): the LAMMPS command fix ehex adds a fixed amount of energy per time to the heated wall atoms and removes it from the cooled ones.

If asked about the cost (from the run log, not in the dissertation): the 20 nanosecond acquisition of the 15 nanowatt case is 20 million steps and took 20 hours 46 minutes on one GPU.
""",
    )
    label(s, "Continuum solver", box=(X_CONT, 0.84, W_COL, 0.42), color=BLUE, align="center")
    label(s, "Molecular dynamics (this work)", box=(X_MD, 0.84, W_COL, 0.42), color=RED, align="center")
    height = W_COL * 92.121 / 322.0
    s.figure(
        FIG / "bk_panel_continuum.png", box=(X_CONT, 1.27, W_COL, height),
        alt="Schematic of the condensing end of the nanochannel as a continuum solver sees it: teal wall blocks, uniform liquid and vapor regions divided into mesh cells, and a red line of zero thickness as the liquid–vapor interface.",
    )
    s.figure(
        FIG / "bk_panel_md.png", box=(X_MD, 1.27, W_COL, height),
        alt="The same window in the MD simulation at 15 nW: teal platinum wall atoms, closely packed blue liquid argon atoms, scattered orange vapor atoms, and paler atoms of intermediate local density that form a diffuse layer between the phases.",
    )
    caption(
        s, "Condensing end of the channel. Left: illustrative mesh. Right: 15 nW H/C rate, atoms shaded by local density.",
        box=(X_CONT, 2.79, X_MD + W_COL - X_CONT, 0.35),
    )
    s.equation(EQ_CONTINUUM, box=(X_CONT, 3.1, W_COL, 0.78), size=19)
    s.equation(EQ_NEWTON, box=(X_MD, 3.1, W_COL, 0.78), size=19)
    comparison(s, [
        ["Unknowns", "ρ, **u**, *T*, *p* in every cell", "Position and velocity of every atom"],
        ["Given", "Equation of state, μ, λ; conditions at the walls and at the interface", "Interatomic potentials; heating/cooling rate"],
        ["Interface", "A surface; its fluxes need a closure", "A layer; its fluxes and *T* jump emerge"],
        ["*T*, ρ, fluxes", "Solved for directly", "Averaged over atoms and time; noisy"],
        ["Reach", "Device scale", "126 nm box; 20 ns sampled"],
    ], top=3.9, heights=(0.38, 0.62, 0.38, 0.38, 0.38))
    s.textbox(
        "**MD needs no interfacial closure, so it can supply one:** α_{e} and α_{c} (Study 1), resistance matrices (Study 2)",
        box=(X_LABEL, 6.2, 12.4, 0.45), size=18, color=BLUE, align="center",
    )
    cite(s, "Sharp-interface models: Chandra et al., 2021, Int. J. Multiphase Flow · LAMMPS: Thompson et al., 2022, Comput. Phys. Commun.", top=6.75)
    return s


def same_problem_slide(deck):
    """B2: one argon nanochannel solved with both methods (Chandra et al., 2021)."""
    s = deck.slide(
        "Title Only",
        title="With the right closures, continuum follows MD",
        notes="""
This is published work by Chandra and co-workers, not mine. They took an MD simulation of an argon nanochannel by Liang and co-workers, 118 nanometers long, and solved the same problem with a finite-element continuum solver. One wall is suddenly heated from 80 to 90 K, and argon evaporates from the film on that wall and condenses on the other.

The continuum solver uses the conservation laws in each phase, and at each interface the Schrage relation for the mass flux and an expression for the temperature jump. The accommodation coefficient, the saturation density and most of the fluid properties come from MD.

The plot shows the evaporation flux in red and the condensation flux in blue. Symbols are MD. The dashed lines are the continuum solver with the liquid at the wall simply set to the wall temperature: it overpredicts both fluxes. The solid lines use the liquid temperature at the wall taken from the MD run, and they follow the MD.

The table gives the error in the mass fluxes against MD at 1.35 nanoseconds. Fixed wall temperature: 21 and 50 percent. With a wall conductance, 44 and 37 megawatts per square meter kelvin, also obtained from the MD data: 6 and 16 percent. With the liquid temperature taken from MD: 7 and 8 percent.

So the continuum equations can work even at this scale, provided the conditions at the walls and at the interfaces are right, and here those came from MD. The vapor temperature was reproduced only moderately well; the authors suspect their approximate temperature-jump relation. That is the gap my second study addresses: the resistance matrix relates the temperature and chemical-potential differences to the heat and mass fluxes together, without an assumed accommodation coefficient. I have not put it in a continuum solver yet; that is the second direction of my future research.

Differences from my system, if asked: theirs is a transient over about 4 nanoseconds between 80 and 90 K, with a vapor mean free path of 19.4 nanometers and liquid films on the end walls. Mine is a steady state with liquid near 110 K, a vapor mean free path of 2.6 nanometers, and channel walls parallel to the flow.

If asked whether the temperature jump matters: in their case, assuming a continuous temperature at the interfaces changed the mass fluxes only slightly, but it gave a completely inaccurate vapor temperature profile. They limit that conclusion to their setup.

If asked about the evaporating meniscus: Ajaev, Ozsipahi and Beskok compared continuum models with non-equilibrium MD for a meniscus in a nanochannel at APS DFD 2023. Ozsipahi and Beskok (2023, Langmuir) point out that continuum models assume that the adsorbed layer does not evaporate, while MD shows that it has a significant role in thin-film evaporation.
""",
    )
    s.figure(
        FIG / "lit_chandra2021_fig01.jpg", box=(0.5, 0.95, 6.0, 3.05),
        alt="Figure 1 of Chandra et al. 2021: top, the MD model, an argon nanochannel with a 6 nm liquid film on each gold end wall and 106 nm of vapor between them, walls at 90 K and 80 K; bottom, the continuum model of the same channel with two liquid regions, a vapor region and sharp interfaces.",
    )
    caption(s, "One argon nanochannel: MD (top), continuum model (bottom)", box=(0.5, 4.02, 6.0, 0.36))
    s.figure(
        FIG / "lit_chandra2021_fig02.jpg", box=(7.6, 0.95, 4.6, 3.05),
        alt="Figure 2 of Chandra et al. 2021: evaporation and condensation mass flux against time from 0 to 4 ns. The continuum solution with a fixed wall temperature, dashed, lies above the MD symbols; the solution with the liquid temperature at the wall taken from MD, solid, follows them.",
    )
    caption(s, "Symbols: MD. Dashed: fixed wall *T*. Solid: liquid *T* from MD.", box=(6.95, 4.02, 5.9, 0.36))
    table(s, [
        ["Wall condition", "Evap.", "Cond."],
        ["Fixed wall temperature", "20.7 %", "50.0 %"],
        ["Wall conductance from MD", "6.0 %", "15.7 %"],
        ["Liquid *T* at wall from MD", "6.5 %", "8.3 %"],
    ], box=(0.4, 4.55, 6.3, 1.7), col_widths=[3.7, 1.3, 1.3], size=18, first_col_left=True)
    caption(s, "Error of the continuum mass fluxes against MD, at 1.35 ns", box=(0.4, 6.28, 6.3, 0.36))
    bullets(s, [
        "At the interface: Schrage flux, with α and ρ_{sat} from MD, and a temperature jump",
        "Vapor temperature: only moderate agreement",
        "**This work** supplies closures that couple heat and mass; testing them in a solver is future research",
    ], box=(6.95, 4.5, 5.9, 2.2), size=18)
    cite(s, "Chandra et al., 2021, Int. J. Multiphase Flow (Figs. 1, 2, Table 2) · MD: Liang et al., 2020, IJHMT", top=6.75)
    return s


def build():
    deck = Deck(title="Backup: molecular dynamics and continuum solvers", author="Ahmet Ata Ersoy")
    methods_slide(deck)
    same_problem_slide(deck)
    return deck


def main():
    target = BUILD / "backup-md-continuum.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
