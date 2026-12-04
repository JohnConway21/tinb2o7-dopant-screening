# Combined defect-equilibrium model (added 2026-12-04, Claude as delegated researcher). No pw.x.
# Question: under the SAME synthesis condition, how many free electrons (and what conductivity) does Ta-doped TNO have vs pristine?
# Species per formula unit (f.u.): Ta x (fixed donor), polarons n, Ti vacancies v (take 4 e), O vacancies w (give 2 e).
#   Charge balance:  n = x + 2w - 4v
#   Ti vacancy:  4e + Ti_Ti + O2 -> V_Ti + TiO2      v / (n/2)^4 = exp(-(dE_Ti - 2 dmu_O)/kT)          (dE_Ti from comp_analysis, +polaron corr.)
#   O vacancy:   O_O -> V_O + 2e + 1/2 O2            w (n/2)^2  = g_O exp(-(E_VO + dmu_O)/kT)            (E_VO at dmu_O = 0, incl. polaron corr.)
#   2 polaron sites (Nb) per f.u.; g_O = number of equivalent O sites per f.u. of the vacancy type (default 1, conservative).
#   Frozen at the synthesis/anneal temperature; ideal dilute solution (no defect-defect interaction). sigma = n e mu at 298 K.
# E_VO: until vo.py finishes, either scanned or CALIBRATED to an experiment: Voskanyan 2022 TGA, TNO in Ar at 1400 C -> TiNb2O6.84 (w = 0.16).
import numpy as np, comp_analysis as C
KB, MU = 8.617333e-5, 1.6e-3
def solve(x, dmu, T, dE_Ti, E_VO, gO=1.0):
    kT = KB * T; a = np.exp(-(dE_Ti - 2 * dmu) / kT); b = gO * np.exp(-(E_VO + dmu) / kT)
    f = lambda n: x + 2 * b / (n / 2) ** 2 - 4 * a * (n / 2) ** 4 - n          # decreasing in n
    lo, hi = 1e-30, 10.0
    for _ in range(300):
        m = np.sqrt(lo * hi)
        if f(m) > 0: lo = m
        else: hi = m
    n = np.sqrt(lo * hi); return n, b / (n / 2) ** 2, a * (n / 2) ** 4        # n, w, v
def sigma(n): return n * 7.32e21 * 1.602e-19 * MU

# Two-temperature version (added 2026-12-04): V_Ti (cation diffusion, slow) frozen at the anneal T_a; V_O (fast O diffusion)
# re-equilibrates with the same gas down to a lower quench temperature T_q (default 900 K), then frozen. Electrons follow.
#   step 1: v = solve(x, dmu(T_a), T_a, ...)[2];  step 2: n = x + 2 w(T_q) - 4 v  with  w (n/2)^2 = g_O exp(-(E_VO + dmu(T_q))/kT_q)
# If 4v > x the Ta electrons are fully compensated and only V_O electrons remain (n set by step 2 alone).
def solve2(x, T_a, T_q, p, dE_Ti, E_VO, gO=1.0, mu_of=None):
    mu_of = mu_of or C.mu
    v = solve(x, mu_of(T_a, p), T_a, dE_Ti, E_VO, gO)[2]
    kT = KB * T_q; b = gO * np.exp(-(E_VO + mu_of(T_q, p)) / kT)
    f = lambda n: x + 2 * b / (n / 2) ** 2 - 4 * v - n
    lo, hi = 1e-30, 10.0
    for _ in range(300):
        m = np.sqrt(lo * hi)
        if f(m) > 0: lo = m
        else: hi = m
    n = np.sqrt(lo * hi); return n, b / (n / 2) ** 2, v

if __name__ == "__main__":
    dE_Ti_pol = C.dE0 + C.POL; dE_Ti_O2 = C.dE0 + C.POL - C.O2C
    # calibrate E_VO on Ar 1400 C (pO2 ~1e-5 atm assumed for flowing Ar) -> w = 0.16, pristine
    dmu_cal = C.mu(1673, 1e-5)
    for lab, dE in (("+pol", dE_Ti_pol), ("+pol+O2", dE_Ti_O2)):
        lo, hi = 0.0, 10.0
        for _ in range(100):
            m = 0.5 * (lo + hi); w = solve(0.0, dmu_cal, 1673, dE, m)[1]
            if w > 0.16: lo = m
            else: hi = m
        E_cal = 0.5 * (lo + hi)
        print(f"[{lab}] E_VO calibrated to Ar/1400C delta=0.16 (dmu_O {dmu_cal:+.2f}): {E_cal:.2f} eV  (pO2 1e-6: ", end="")
        lo2, hi2 = 0.0, 10.0
        for _ in range(100):
            m = 0.5 * (lo2 + hi2); w = solve(0.0, C.mu(1673, 1e-6), 1673, dE, m)[1]
            if w > 0.16: lo2 = m
            else: hi2 = m
        print(f"{0.5*(lo2+hi2):.2f} eV)")
        for E_VO in (E_cal - 0.5, E_cal, E_cal + 0.5):
            print(f"   E_VO = {E_VO:.2f} eV")
            for nme, dmu in C.conds:
                T = 1373 if "1100" in nme else 1173; row = []
                for x in (0.0, 0.05, 0.10):
                    n, w, v = solve(x, dmu, T, dE, E_VO); row.append(f"x={x:.2f}: n {n:7.1e} sig {sigma(n):7.1e}")
                print(f"     {nme:30s} " + " | ".join(row))
        print(f"   two-temperature (V_Ti frozen at anneal, V_O re-equilibrated to 900 K), E_VO = {E_cal:.2f} eV:")
        for nme, T, p in (("air 900 C", 1173, 0.21), ("Ar 1e-5 900 C", 1173, 1e-5), ("5% H2 900 C", 1173, C.p_H2(1173))):
            row = []
            for x in (0.0, 0.05, 0.10):
                pq = p if "H2" not in nme else C.p_H2(900)
                n, w, v = solve2(x, T, 900, p, dE, E_cal, mu_of=lambda TT, pp, nme=nme: C.mu(TT, C.p_H2(TT) if "H2" in nme else pp))
                row.append(f"x={x:.2f}: n {n:7.1e} sig {sigma(n):7.1e}")
            print(f"     {nme:30s} " + " | ".join(row))
