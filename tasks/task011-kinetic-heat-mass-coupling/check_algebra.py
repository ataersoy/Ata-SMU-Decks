"""Numerical checks of the relations behind the slide and its notes (task011).

Run: ~/.local/share/defense-deck/venv/bin/python -I check_algebra.py

Ideal monatomic vapor, one accommodation coefficient a, fluxes positive from liquid to vapor.
1. Chen 2024, Eqs. (1) and (2a), minus the enthalpy flux 5/2 R Tv Jm, equals Struchtrup &
   Ottinger 2023, Eqs. (A1) and (A2) with gamma = 0: one mass flux and one vapor-side heat flux.
2. Linearized, the two fluxes give a symmetric resistance matrix equal to Eq. (A7), gamma = 0.
3. The linearized mass flux alone is L (X_mu^V - 1/2 R Tl X_q): the cross term is already in HKS.
"""

import numpy as np

R, TL, PSAT = 208.13, 110.0, 49.44 * 208.13 * 110.0  # argon; rho_v_sat of the dissertation's EMD case


def fluxes(a, tv, pv):
    c = 2 * a / (2 - a)
    rs, rv = PSAT / (R * TL), pv / (R * tv)
    m = c * np.sqrt(R / (2 * np.pi)) * (rs * np.sqrt(TL) - rv * np.sqrt(tv))
    q = c * R * np.sqrt(2 * R / np.pi) * (rs * TL**1.5 - rv * tv**1.5)
    return m, q - 2.5 * R * tv * m


def struchtrup(a, tv, pv):
    c = 2 * a / (2 - a)
    j = c * (PSAT / np.sqrt(2 * np.pi * R * TL) - pv / np.sqrt(2 * np.pi * R * tv))
    return j, (2 * R * TL - 2.5 * R * tv) * j + 2 * c * pv * R * (TL - tv) / np.sqrt(2 * np.pi * R * tv)


def forces(tv, pv):
    return 2.5 * R * (1 - tv / TL + np.log(tv / TL)) - R * np.log(pv / PSAT), 1 / tv - 1 / TL


for a in (0.47, 0.7, 1.0):
    assert np.allclose(fluxes(a, 118.0, 0.93 * PSAT), struchtrup(a, 118.0, 0.93 * PSAT), rtol=1e-10)
    e, states = 1e-5, []
    for dt, dp in ((e, 0), (0, e)):
        hi, lo = (TL * (1 + dt), PSAT * (1 + dp)), (TL * (1 - dt), PSAT * (1 - dp))
        states.append((np.subtract(fluxes(a, *hi), fluxes(a, *lo)), np.subtract(forces(*hi), forces(*lo))))
    flux, force = (np.column_stack(v) for v in zip(*states))
    r = force @ np.linalg.inv(flux)  # X = r J, rows (mu, q), columns (m, q^V)
    s = np.sqrt(2 * np.pi * R * TL) / PSAT
    scaled = r / s / np.array([[R, 1 / TL], [1 / TL, 1 / (R * TL**2)]])
    a7 = np.array([[1 / a - 7 / 16 * (1 - 9 / 7 * (1 - a)) / a, (2 - a) / (8 * a)], [(2 - a) / (8 * a), (2 - a) / (4 * a)]])
    assert np.allclose(scaled, a7, rtol=1e-4), (scaled, a7)
    big_l = 2 * a / (2 - a) / s / R
    tv, pv = TL * 1.0001, PSAT * 0.9999
    x_mu, x_q = forces(tv, pv)
    assert np.isclose(fluxes(a, tv, pv)[0], big_l * (x_mu - 0.5 * R * TL * x_q), rtol=1e-3)
    print(f"a = {a}: forms agree; matrix symmetric and equal to (A7):", np.round(scaled, 4).tolist())
