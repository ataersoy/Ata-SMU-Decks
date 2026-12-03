"""Numerical check of the relations on the slide (task016).

Run: ~/.local/share/defense-deck/venv/bin/python -I check_derivation.py

An invented analytic profile, not the dissertation's data: T(x) with an interfacial step and a
slow vapor relaxation, h(x) with its own latent-heat step. J_e and J_m are constant and negative
(condensation), and J_q(x) = J_e - J_m h(x). X_q and the entropy production are computed directly
from T(x) and J_q(x), then compared with the resistance forms, at several upper boundaries x_u.
"""

import numpy as np


def integral(y, x):
    return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


JM, H_INF = -100.0, 160e3  # kg/(m^2 s), J/kg (h_l is about zero)
JE = JM * H_INF
x = np.linspace(0.0, 900e-10, 400_001)
step = 0.5 * (1 + np.tanh((x - 18e-10) / 5e-10))
tail = np.exp(-x / 150e-10)
inv_t = 1 / (112 + step * (14 - 9 * tail))
h = step * (H_INF - 23e3 * tail)
jq = JE - JM * h
slope = np.gradient(inv_t, x, edge_order=2)
r_qq = slope / jq
assert (jq < 0).all() and (r_qq >= 0).all()

for xu in (35e-10, 200e-10, 587e-10, 900e-10):
    n = int(np.searchsorted(x, xu, side="right"))
    xs, r, dh = x[:n], r_qq[:n], (H_INF - h)[:n]
    x_q = inv_t[n - 1] - inv_t[0]
    sigma = integral(jq[:n] * slope[:n], xs)
    r_qmu, r_mumu = integral(r * dh, xs), integral(r * dh**2, xs)
    assert np.isclose(x_q, r_qmu * JM, rtol=1e-6)
    assert np.isclose(sigma, r_mumu * JM**2, rtol=1e-6) and sigma > 0
    # the chemical force from its own definition (near-isobaric Gibbs-Duhem), far-field convention
    x_mu = -integral(h[:n] * slope[:n], xs) + H_INF * x_q
    assert np.isclose(x_mu, r_mumu * JM, rtol=1e-6)
    # liquid- and vapor-side conventions: R_qq terms stay, the two values do not change
    for h_a in (h[0], h[np.searchsorted(x, 35e-10)]):
        d = h_a - h[:n]
        ja = JE - JM * h_a
        rqq, rqm, rmm = integral(r, xs), integral(r * d, xs), integral(r * d**2, xs)
        assert np.isclose(x_q, rqm * JM + rqq * ja, rtol=1e-6)
        assert np.isclose(sigma, ja * x_q + JM * (rmm * JM + rqm * ja), rtol=1e-6)
    print(f"x_u = {xu * 1e10:4.0f} A: X_q = {x_q:.6e} = {r_qmu * JM:.6e};  sigma = {sigma:.6e} = {r_mumu * JM**2:.6e}")
