# Compensation analysis (2026-12-03, Claude as delegated researcher). Reads energies, no pw.x.
# Reaction (comp.py header): D + O2 -> C + TiO2,  dE(dmu_O) = E(C) + E(TiO2) - E(D) - E(O2) - 2*dmu_O
# dE < 0: Ti vacancies form and eat the 4 Ta electrons; dE > 0: the electrons survive.
# If relax_comp_D is not finished, E(D) is ESTIMATED as E(P) + 4*[E(B) - E(P)]
#   P = relaxed neutral pristine 90-atom cell, B = 1 Ta on Ti, neutral, delocalized electron (scf_TaTi_e_sc, accepted mean).
#   This ignores Ta-Ta interaction and band filling (4 e in one cell); labelled PRELIMINARY.
# If C is still relaxing, its last energy is used (relaxation only lowers E(C) -> dE only goes down).
# Corrections (stated in RESULTS.md beforehand):
#   polaron: each of the 4 electrons in D can lower its energy by localizing, E_trap ~0.116 eV (computed) -> dE += 4*0.116
#   O2 overbinding (PBE): Wang/Ceder fit ~1.36 eV per O2 -> E(O2) raised by 1.36 eV -> dE -= 1.36   (shown with and without)
# dmu_O(T, pO2) = dmu_O(T, 1 atm) + kT/2 ln(pO2/1 atm); dmu_O(T, 1 atm) from Reuter & Scheffler PRB 65, 035406 (2001), Table I,
#   linearly extrapolated above 1000 K. H2/H2O buffer: pO2 from H2 + 1/2 O2 -> H2O, dG0 ~ -176 kJ/mol at 1173 K (approx.).
import re, os, glob, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
RY = 13.605693; KB = 8.617333e-5

def last_E(name):
    fs = sorted(glob.glob(name + ".out") + glob.glob(name + "_r[0-9].out"))
    if not fs: return None, None
    t = open(fs[-1], errors="ignore").read()
    e = re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", t, re.M)
    return (float(e[-1]) if e else None), ("bfgs converged" in t or os.path.exists(fs[-1][:-4] + ".accepted"), fs[-1])

E_TiO2, E_O2 = -267.09470098, -83.03921015
E_P, E_B = -10294.44101131, -10837.91282668
EC, (cdone, cf) = last_E("relax_comp_C")
# 2026-12-07: the Ti vacancy next to Ta (site 1) was 1.62 eV lower unrelaxed; relax_comp_Cv1 is its relaxation. Use the LOWER compensated-cell energy
# (the vacancy takes its most stable site). While Cv1 is still relaxing its last energy is an upper bound, so the min is still a valid (upper-bound) choice.
_v1 = last_E("relax_comp_Cv1")
if _v1[0] is not None and _v1[0] < EC: EC, (cdone, cf) = _v1[0], _v1[1]
ED, dinfo = last_E("relax_comp_D")
d_est = not (dinfo and dinfo[0])
if d_est: ED = E_P + 4 * (E_B - E_P)
dE0 = (EC + E_TiO2 - ED - E_O2) * RY        # eV, at dmu_O = 0
POL, O2C = 4 * 0.116, 1.36

T_RS = np.array([300, 400, 500, 600, 700, 800, 900, 1000]); M_RS = np.array([-0.27, -0.38, -0.50, -0.61, -0.73, -0.85, -0.98, -1.10])
def mu1(T): return np.interp(T, T_RS, M_RS) if T <= 1000 else -1.10 - 0.125 * (T - 1000) / 100
def mu(T, p): return mu1(T) + 0.5 * KB * T * np.log(p)
def p_H2(T, ratio_H2O_H2=1e-3, dG=-176e3): return (ratio_H2O_H2 * np.exp(dG / (8.314 * T))) ** 2
conds = [("air, 900 C", mu(1173, 0.21)), ("air, 1100 C", mu(1373, 0.21)), ("Ar (pO2 1e-5 atm), 900 C", mu(1173, 1e-5)),
         ("5% H2/Ar (H2O/H2 1e-3), 900 C", mu(1173, p_H2(1173)))]

print(f"E(C) = {EC:.8f} Ry ({'converged' if cdone else 'STILL RELAXING, upper bound'}, {cf})")
print(f"E(D) = {ED:.8f} Ry ({'ESTIMATE from 1-Ta cell x4: PRELIMINARY' if d_est else 'computed, ' + dinfo[1]})")
print(f"dE(dmu_O=0): raw {dE0:+.2f} eV | +polaron {dE0 + POL:+.2f} | +polaron +O2 corr {dE0 + POL - O2C:+.2f}")
for lab, add in (("raw", 0), ("+polaron", POL), ("+polaron+O2corr", POL - O2C)):
    print(f"  crossover dmu_O ({lab}): {(dE0 + add) / 2:+.2f} eV   (electrons survive only below this)")
for n, m in conds:
    print(f"  {n:32s} dmu_O = {m:+.2f} eV -> dE = {dE0 - 2*m:+.2f} raw, {dE0 + POL - 2*m:+.2f} +pol, {dE0 + POL - O2C - 2*m:+.2f} +pol+O2")

# --- Dilute-limit mass action (added 2026-12-03): what fraction of Ta electrons survive at a real doping level? ---
# Per formula unit: Ta x (fixed), free polarons n, Ti vacancies v. Charge balance x = n + 4v.
# Reaction 4 e(polaron) + Ti_Ti + O2 -> V_Ti + TiO2; ideal-solution equilibrium (polaron sites: 2 Nb per f.u.; V_Ti sites: 1 per f.u.):
#   v / (n/2)^4 = exp(-dE/kT), dE = supercell reaction energy at that dmu_O (with polaron correction; +/- O2 correction).
# Frozen in at the synthesis temperature (900 C). Interactions between defects and the 4/9 e-per-f.u. supercell density are ignored.
def surviving(dE, x=0.05, T=1173):
    K = np.exp(min(-dE / (KB * T), 700)); lo, hi = 0.0, x
    for _ in range(200):
        n = 0.5 * (lo + hi); v = K * (n / 2) ** 4
        if n + 4 * v > x: hi = n
        else: lo = n
    return n / x
if __name__ == "__main__":
    print("Fraction of Ta electrons surviving (x = 0.05, frozen at the synthesis temperature) and sigma = n e mu (mu 1.6e-3 cm2/Vs):")
    for nme, m in conds:
        for lab, add in (("+pol", POL), ("+pol+O2", POL - O2C)):
            f = surviving(dE0 + add - 2 * m, T=1373 if "1100" in nme else 1173); print(f"  {nme:32s} {lab:8s} survive {f:8.2e}  sigma {f*0.05*7.32e21*1.602e-19*1.6e-3:8.1e} S/cm")
