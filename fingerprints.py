# Lab-testable fingerprints of the prediction (2026-12-05, Claude). No pw.x.
# (1) Seebeck coefficient of small polarons, Heikes formula: S = -(kB/e) ln[ beta (1 - c) / c ], c = n / (polaron sites per f.u. = 2 Nb), beta = 2 (spin, one
#     electron per site). Measures the carrier fraction directly, independent of mobility.
# (2) Temperature dependence: small-polaron hopping, fixed carrier number (frozen defects): sigma T = A exp(-Ea/kT), Ea = 0.106 (Ta) - 0.112 (pristine) eV
#     (adiabatic, linear-path upper bound). Pristine without donors: carriers thermally created across the gap -> Ea ~ Eg/2 ~ 1.5 eV (gap ~3 eV).
import numpy as np, comp_analysis as C
KB = 8.617333e-5
def seebeck(n): c = n / 2; return -KB * 1e6 * np.log(2 * (1 - c) / c)    # uV/K
print("Seebeck (uV/K, room T) vs electrons per f.u.:")
cases = [("Li0.25TiNb2O7 (Griffith check, n = 0.25)", 0.25)]
for nme, i in (("air 900 C", 0), ("Ar 1e-5 900 C", 2), ("5% H2 900 C", 3)):
    for x in (0.01, 0.05):
        lo = C.surviving(C.dE0 - C.O2C - 2 * C.conds[i][1], x=x); hi = C.surviving(C.dE0 + C.POL - 2 * C.conds[i][1], x=x)
        cases.append((f"Ta {x:.2f}, {nme}, kept {lo:.1e}-{hi:.1e}", (x * lo, x * hi)))
for nme, n in cases:
    if isinstance(n, tuple): print(f"  {nme:52s} n {n[0]:.1e}-{n[1]:.1e}: S = {seebeck(n[1]):6.0f} to {seebeck(n[0]):6.0f} uV/K")
    else: print(f"  {nme:52s} n {n:.2f}: S = {seebeck(n):6.0f} uV/K")
print("\nsigma(T) for Ta-doped (frozen n): ratio sigma(T)/sigma(298 K) = (298/T) exp(-Ea/k (1/T - 1/298)), Ea = 0.106 eV:")
for T in (200, 250, 298, 350, 400):
    print(f"  {T} K: {298/T*np.exp(-0.106/KB*(1/T-1/298)):.2f}")
