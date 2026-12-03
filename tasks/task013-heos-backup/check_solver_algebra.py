"""Check the equations on the HEOS slides. Prints only; nothing here is shown on a slide.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I check_solver_algebra.py

1. The derivative formulas of slides 1-3 against CoolProp's argon (Tegeler et al. 1999).
2. The change of heat-flux convention and the far-field form of the two rows, against the
   dissertation's Appendix A tables.
3. The solver of slides 4 and 6 on a manufactured state: fluxes are chosen, the matrix is made
   consistent with them, and the solver has to return them, with T_inf known and with T_b known.
4. The vapor part of R_qq(x_f) from 1/(lambda T^2) alone, against the Appendix A tables.
"""

import numpy as np
from CoolProp import AbstractState
import CoolProp as CP
from scipy.integrate import quad
from scipy.optimize import brentq

# Appendix A tables (tab:film_matrix_liquid_reference, tab:resistivity_matrix, tab:production_parameters).
NW = [12, 13, 14, 15, 16, 17, 18]
R_QQ = np.array([2.7444, 2.3913, 2.6721, 2.8540, 2.7382, 2.8411, 2.8329]) * 1e-11
R_QM_L = np.array([-3.0068, -2.5838, -2.9097, -3.1432, -3.0325, -3.2019, -3.2008]) * 1e-6
R_MM_L = np.array([35.4983, 30.3610, 34.3603, 37.6273, 36.7609, 39.7121, 39.9182]) * 1e-2
R_QM = np.array([0.8147, 0.9794, 1.2095, 1.4388, 1.6883, 2.1295, 2.1686]) * 1e-6
R_MM = np.array([4.9743, 6.4551, 8.1495, 10.2630, 13.5859, 19.5878, 20.3535]) * 1e-2
D_HL = np.array([139.25, 149.01, 154.16, 160.55, 172.41, 187.65, 189.54]) * 1e3
R_EFF = np.array([2.9652, 2.9049, 2.6306, 2.3540, 2.1267, 1.8946, 1.8002]) * 1e-10
X_F = [407.9, 529.0, 558.8, 587.3, 668.7, 768.5, 765.0]
J_M = np.array([1.1312, 1.0715, 1.0747, 1.0966, 1.0636, 1.0060, 1.0344]) * -1e3
A_V = [120.51, 122.21, 126.83, 131.81, 134.93, 140.79, 142.76]
T_INF = [131.18, 147.58, 158.46, 170.02, 189.40, 214.60, 218.39]
LAM = np.array([0.8429, 0.9312, 0.9853, 1.0512, 1.1335, 1.2341, 1.2637]) * 1e-2
ELL = [104.1, 129.3, 140.0, 150.9, 174.5, 207.3, 208.0]

AR = AbstractState("HEOS", "Argon")
RS = AR.gas_constant() / AR.molar_mass()


def check(name, error, limit):
    print(f"{'ok  ' if error < limit else 'FAIL'} {name}: {error:.2e} (limit {limit:g})")
    assert error < limit, name


def heos():
    worst = dict(p=0, s=0, h=0, mu=0, cp=0, path=0, gd=0)
    for T, rho in ((110.0, 1260.0), (130.0, 45.0), (170.0, 40.0), (218.0, 34.0)):
        AR.update(CP.DmassT_INPUTS, rho, T)
        delta, tau = AR.delta(), AR.tau()
        a0, ar = AR.alpha0(), AR.alphar()
        a = AR.umass() - T * AR.smass()
        got = dict(
            p=rho * RS * T * (1 + delta * AR.dalphar_dDelta()),
            s=RS * (tau * (AR.dalpha0_dTau() + AR.dalphar_dTau()) - a0 - ar),
            h=RS * T * (1 + tau * (AR.dalpha0_dTau() + AR.dalphar_dTau()) + delta * AR.dalphar_dDelta()),
            mu=RS * T * (1 + a0 + ar + delta * AR.dalphar_dDelta()),
        )
        ref = dict(p=AR.p(), s=AR.smass(), h=AR.hmass(), mu=AR.gibbsmass())
        for key in got:
            worst[key] = max(worst[key], abs(got[key] / ref[key] - 1))
        # The forms without reduced variables, h = a + Ts + p/rho and mu = a + p/rho.
        worst["h"] = max(worst["h"], abs((a + T * AR.smass() + AR.p() / rho) / AR.hmass() - 1))
        worst["mu"] = max(worst["mu"], abs((a + AR.p() / rho) / AR.gibbsmass() - 1))
        # c_p as the derivative of h along a path (slide 3), here along the isobar.
        hT = AR.first_partial_deriv(CP.iHmass, CP.iT, CP.iDmass)
        hr = AR.first_partial_deriv(CP.iHmass, CP.iDmass, CP.iT)
        slope = AR.first_partial_deriv(CP.iDmass, CP.iT, CP.iP)
        worst["cp"] = max(worst["cp"], abs((hT + hr * slope) / AR.cpmass() - 1))
        # Gibbs-Duhem at constant p: d(mu/T) = h d(1/T), used in Chapter 4.
        p0, h0, dT = AR.p(), AR.hmass(), 0.01
        phase = CP.iphase_liquid if rho > 535 else CP.iphase_gas
        AR.specify_phase(phase)
        g = []
        for t in (T - dT, T + dT):
            AR.update(CP.PT_INPUTS, p0, t)
            g.append(AR.gibbsmass() / t)
        AR.unspecify_phase()
        worst["gd"] = max(worst["gd"], abs((g[1] - g[0]) / (h0 * (1 / (T + dT) - 1 / (T - dT))) - 1))
    for key in ("p", "s", "h", "mu", "cp", "gd"):
        check(f"HEOS {key}", worst[key], 1e-5)


def conventions():
    qm = R_QM_L + D_HL * R_QQ
    mm = R_MM_L + 2 * D_HL * R_QM_L + D_HL**2 * R_QQ
    check("R_qmu from liquid side to far field", np.max(np.abs(qm / R_QM - 1)), 2e-3)
    check("R_mumu from liquid side to far field", np.max(np.abs(mm / R_MM - 1)), 2e-2)
    # Both rows in the two conventions give the same forces: X_q = R_qmu J_m, X_mu^inf = R_mumu J_m.
    jq = J_M * D_HL
    xq, xmu_l = R_QQ * jq + R_QM_L * J_M, R_QM_L * jq + R_MM_L * J_M
    check("X_q = R_qmu J_m", np.max(np.abs(xq / (R_QM * J_M) - 1)), 2e-3)
    check("X_mu^inf = X_mu^L + (h_inf - h_l) X_q = R_mumu J_m", np.max(np.abs((xmu_l + D_HL * xq) / (R_MM * J_M) - 1)), 2e-2)


def prop(T, p, phase):
    AR.specify_phase(CP.iphase_liquid if phase == "l" else CP.iphase_gas)
    AR.update(CP.PT_INPUTS, p, T)
    out = AR.hmass(), AR.gibbsmass(), AR.cpmass()
    AR.unspecify_phase()
    return out


def solver():
    """Real argon at 0.9 MPa, T_l 110 K (subcooled), T_v 125 K, T_inf 165 K, J_m -1000: all recovered."""
    p, Tl, Tv, Tinf, Jm, lam = 0.9e6, 110.0, 125.0, 165.0, -1000.0, 0.0105
    psat = CP.CoolProp.PropsSI("P", "T", Tl, "Q", 0, "Argon")
    print(f"     manufactured state: p = {p/1e6:.2f} MPa, p_sat(T_l) = {psat/1e6:.2f} MPa")
    hl, ml, _ = prop(Tl, p, "l")

    def forces(Tv_, Tinf_):
        hinf = prop(Tinf_, p, "v")[0]
        xq = 1 / Tv_ - 1 / Tl
        return xq, ml / Tl - prop(Tv_, p, "v")[1] / Tv_ + hinf * xq, hinf - hl

    xq, xmu, D = forces(Tv, Tinf)
    # A matrix consistent with that state: R_qq free, the other two from the far-field rows.
    rqq = 2.8e-11
    rqm_l = xq / Jm - D * rqq
    rmm_l = xmu / Jm - 2 * D * rqm_l - D**2 * rqq
    check("manufactured matrix is positive definite", 0.0 if rmm_l > 0 and rqq * rmm_l > rqm_l**2 else 1.0, 0.5)

    def residual(Tv_, Tinf_):
        a, b, d = forces(Tv_, Tinf_)
        rqm, rmm = rqm_l + d * rqq, rmm_l + 2 * d * rqm_l + d * d * rqq
        return a / rqm - b / rmm, a / rqm

    def solve(Tinf_):
        grid = np.linspace(Tl + 3, Tinf_ - 0.5, 60)
        values = [residual(t, Tinf_)[0] for t in grid]
        roots = [brentq(lambda t: residual(t, Tinf_)[0], a, b, xtol=1e-12) for a, b, u, v in zip(grid[:-1], grid[1:], values[:-1], values[1:]) if u * v < 0]
        return roots, [residual(t, Tinf_)[1] for t in roots]

    roots, fluxes = solve(Tinf)
    print(f"     T_inf known: roots T_v = {np.round(roots, 3)}, J_m = {np.round(fluxes, 2)}")
    best = int(np.argmin(np.abs(np.array(roots) - Tv)))
    check("solver with T_inf returns J_m", abs(fluxes[best] / Jm - 1), 1e-6)

    # Known point inside the conductive region: T_inf becomes the fourth unknown.
    cp = (prop(Tinf, p, "v")[0] - prop(Tv, p, "v")[0]) / (Tinf - Tv)
    s = 150e-10
    Tb = Tinf - (Tinf - Tv) * np.exp(-s * abs(Jm) * cp / lam)

    def mismatch(Tinf_):
        r, f = solve(Tinf_)
        k = int(np.argmin(np.abs(np.array(r) - Tv)))
        return Tinf_ - (Tinf_ - r[k]) * np.exp(-s * abs(f[k]) * cp / lam) - Tb

    found = brentq(mismatch, Tinf - 6, Tinf + 6, xtol=1e-9)
    check("solver with T_b at x_b returns T_inf", abs(found / Tinf - 1), 1e-6)
    # Energy balance: conduction at x_v equals J_m (h_inf - h_v) for constant c_p.
    ell = lam / (abs(Jm) * cp)
    jqv = -lam * (Tinf - Tv) / ell
    check("J_q at x_v", abs(jqv / (Jm * (prop(Tinf, p, "v")[0] - prop(Tv, p, "v")[0])) - 1), 1e-9)


def vapor_part():
    ratio = []
    for i in range(len(NW)):
        T = lambda x: T_INF[i] - (T_INF[i] - A_V[i]) * np.exp(-(x - 21.80) / ELL[i])
        ratio.append(quad(lambda x: 1e-10 / (LAM[i] * T(x) ** 2), 35.0, X_F[i])[0] / (R_EFF[i] - R_QQ[i]))
    print("     vapor part from properties / tabulated:", np.round(ratio, 4))
    check("R_qq from x_v to x_f = int dx/(lambda T^2)", np.max(np.abs(np.array(ratio) - 1)), 1e-2)


if __name__ == "__main__":
    heos()
    conventions()
    solver()
    vapor_part()
