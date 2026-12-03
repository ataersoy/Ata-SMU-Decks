"""Standalone backup slide: the vapor thermal conductivity from Chapman-Enskog theory.

    make DECK=backup_chapman_enskog          (from deck/)

One Q&A backup slide as a file of its own. It
belongs with the HEOS slides (an HEOS gives no conductivity); sources and the figure script are in
tasks/task013-heos-backup. Numbers: Appendix A, Vapor Thermal Conductivity.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .backup_heos import TEAL, heading_card, tight_bullets
from .defense_parts.common import BLUE, FIG, LIGHT_BLUE, LIGHT_TEAL, cite

E_LAMBDA = r"\lambda^{LJ} = \frac{75}{64}\,\frac{k_B}{\sigma^{2}\,\Omega^{(2,2)*}(T^{*})}\sqrt{\frac{k_B T}{\pi m_a}}, \quad T^{*} = \frac{k_B T}{\varepsilon}"
E_OMEGA = r"\Omega^{(2,2)*} = \frac{1.16145}{(T^{*})^{0.14874}} + \frac{0.52487}{e^{0.77320\,T^{*}}} + \frac{2.16178}{e^{2.43787\,T^{*}}}"
E_ELL = r"\ell = \frac{\lambda^{LJ}}{|J_m|\,c_p^{MD}}"

NOTES = """
Short answer: the vapor conductivity in my model is calculated from the interaction potential of the simulations with Chapman–Enskog theory. It is not fitted to the temperature or enthalpy profiles.

Where it comes from. Chapman–Enskog theory solves the Boltzmann equation for a dilute gas close to local equilibrium. The gas carries heat because its atoms move between collisions, so the conductivity needs two things: how fast the atoms move, which is the square root of k B T over the mass, and how large they are for each other in a collision, which is sigma squared times the collision integral omega. This is the first approximation of the theory for a monatomic gas, and it has no internal energy modes to add. The density cancels: at higher density there are more carriers, but each travels a shorter distance.

The prefactor: for a monatomic gas the conductivity is 15 fourths of k B over m times the viscosity, and the viscosity has the prefactor 5 sixteenths. The product is 75 over 64.

The collision integral. It averages the deflection of two colliding atoms over all impact parameters and energies, relative to hard spheres. For hard spheres it is 1, the dashed line. For the Lennard-Jones potential it depends only on the reduced temperature. The attraction deflects slow atoms more, so omega is larger at low temperature: it falls from 1.66 to 1.22 over the range of my vapor. That makes the conductivity lower than for hard spheres, and it rises faster with temperature. I evaluate it with the correlation of Neufeld, Janzen and Aziz. The slide shows its three main terms; the calculation also includes their small oscillating term, which changes omega by less than 0.1 percent here.

The inputs are the potential parameters: sigma 3.405 angstroms, epsilon over k B 120.96 kelvin, and the argon mass.

Is the gas dilute enough? Over the sampled vapor the reduced density is 0.021 to 0.040, which is low enough that the dilute-gas result applies.

How it is used. I evaluate it at the temperature of every MD bin and average over the bins. The points are the averages over 60 to 300 angstroms, from 8.36 at 12 nanowatts to 11.71 at 18 nanowatts, in milliwatts per meter kelvin. They are drawn at the mean temperature of those bins. With the measured mass flux and the MD heat capacity, the conductivity sets the convection–diffusion length ell. For ell the average runs over all sampled vapor bins of the case, so that value is slightly higher; Appendix A lists both.

Comparison. The real-argon correlation of Lemmon and Jacobsen is 5.4 to 13.3 percent higher. It is a comparison only.

If asked why not take the conductivity from the MD temperature gradient: the conductive heat flux divided by the gradient needs a derivative of noisy data, and it would make the length depend on the profile that I want to reconstruct. The independent check on the raw profiles is ell MD, the fit in which only ell is released.

If asked about the cut-off: the collision integral is for the full 12-6 potential, and the simulations truncate it at 3 sigma. I did not correct for that.

If asked about a worked number (arithmetic with the formula, not in the dissertation): at 150 kelvin the reduced temperature is 1.24, omega is 1.43 and the conductivity is 9.7 milliwatts per meter kelvin.
"""


def slide(deck):
    s = deck.slide("Title Only", title="Vapor conductivity λ from Chapman–Enskog theory", notes=NOTES)
    x, w = 0.4, 6.75
    heading_card(s, (x, 0.88, w, 1.5), "Dilute monatomic gas, Lennard-Jones potential", fill=LIGHT_BLUE, heading_color=BLUE)
    s.equation(E_LAMBDA, box=(x + 0.05, 1.4, w - 0.1, 0.92), size=18)
    heading_card(s, (x, 2.5, w, 1.45), "Collision integral: deflection in a collision", fill=LIGHT_TEAL, heading_color=TEAL)
    s.equation(E_OMEGA, box=(x + 0.05, 3.02, w - 0.1, 0.86), size=17)
    tight_bullets(s, [
        "Inputs: σ = 3.405 Å, ε/*k*_{B} = 120.96 K and the argon mass",
        "Ω = 1 for hard spheres; attraction raises it at low *T*",
        "Independent of density: valid for a dilute gas, and here ρσ^{3}/*m*_{a} = 0.021–0.040",
        "Evaluated in every MD bin, then averaged",
    ], box=(x, 4.08, w, 2.0), gap=5)
    s.figure(
        FIG / "bk_chapman_enskog.pdf", box=(7.35, 0.9, 5.6, 4.1),
        alt="Thermal conductivity against temperature from 95 to 235 K. The Lennard-Jones curve rises from about 6 to 15 milliwatts per meter kelvin and lies below the dashed hard-sphere curve. Points for the cases from 12 to 18 nW lie on the Lennard-Jones curve, from 8.36 to 11.71. The range of the MD vapor bins is shaded.",
    )
    s.caption("Points: averages over the MD bins, 60–300 Å", box=(7.35, 5.0, 5.6, 0.36), size=14, align="center")
    s.textbox("Sets the length", box=(7.9, 5.6, 2.0, 0.4), size=18)
    s.equation(E_ELL, box=(9.9, 5.35, 2.6, 0.86), size=19)
    s.textbox(
        "**From the potential and the MD temperature, not fitted; real argon is 5.4–13.3 % higher**",
        box=(0.4, 6.22, 12.5, 0.45), size=20, color=BLUE, align="center",
    )
    cite(s, "Hirschfelder, Curtiss & Bird, 1954 · Ω: Neufeld et al., 1972, J. Chem. Phys. (sine term, < 0.1 %, not shown) · Real argon: Lemmon & Jacobsen, 2004, Int. J. Thermophys.", top=6.74, height=0.5)
    return s


def build():
    deck = Deck(title="Backup: vapor conductivity from Chapman–Enskog theory", author="Ahmet Ata Ersoy")
    slide(deck)
    return deck


def main():
    target = BUILD / "backup-chapman-enskog.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
