# O-vacancy analysis (2026-12-05, Claude). No pw.x. Run after vo.py steps finish (works with whatever is done).
# E_VO(dmu_O = 0) = E(VO cell) + E(O2)/2 - E(P)     neutral vacancy, its 2 electrons delocalized (nspin 1), same as comp D treatment.
# Corrections, same as comp_analysis: polaron gain of the 2 released electrons (-2 x 0.116 eV, they localize in reality),
#   O2 overbinding (+1.36/2 eV if E(O2) is raised by 1.36). Shown with and without.
# Then the combined defect model (defect_model.solve / solve2) with the COMPUTED E_VO and the final dE_Ti -> Ta vs pristine at the same condition.
import re, os, glob, numpy as np, comp_analysis as C, defect_model as M
def E_of(name):
    fs = sorted(glob.glob(name + ".out") + glob.glob(name + "_r[0-9].out"))
    if not fs: return None, None
    t = open(fs[-1], errors="ignore").read(); e = re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", t, re.M)
    done = ("bfgs converged" in t) or os.path.exists(fs[-1][:-4] + ".accepted") or ("JOB DONE" in t and "scf" in name)
    return (float(e[-1]) if e else None), (done, fs[-1])
def best_EVO():
    """Lowest computed E_VO(dmu_O=0) raw in eV, its (site, kind), and whether it is relaxed+done. None if nothing computed."""
    r = {}
    for o in (12, 16, 26):
        for kind in ("scf", "relax"):
            E, info = E_of(f"{kind}_vo{o}")
            if E is not None: r[(o, kind)] = ((E + C.E_O2 / 2 - C.E_P) * C.RY, info[0])
    if not r: return None
    relaxed = {k: v for k, v in r.items() if k[1] == "relax"}
    pool = relaxed if relaxed else r
    k = min(pool, key=lambda q: pool[q][0]); return pool[k][0], k, (k[1] == "relax" and pool[k][1])
if __name__ == "__main__":
    rows = {}
    for o in (12, 16, 26):
        for kind in ("scf", "relax"):
            E, info = E_of(f"{kind}_vo{o}")
            if E is None: continue
            Ef = (E + C.E_O2 / 2 - C.E_P) * C.RY; rows[(o, kind)] = Ef
            print(f"{kind}_vo{o}: E = {E:.8f} Ry ({'done' if info[0] else 'RUNNING'}) -> E_VO(0) raw {Ef:.2f} eV")
    if not rows: raise SystemExit("no vo energies yet")
    best = min(rows, key=rows.get); E_raw = rows[best]
    print(f"lowest: O{best[0]} ({best[1]}), E_VO(0) raw {E_raw:.2f} eV" + ("  [unrelaxed: upper bound]" if best[1] == "scf" else ""))
    for lab, ev, dti in (("+pol", E_raw - 2 * 0.116, C.dE0 + C.POL), ("+pol+O2", E_raw - 2 * 0.116 + 0.68, C.dE0 + C.POL - C.O2C)):
        print(f"\n[{lab}] E_VO = {ev:.2f} eV, dE_Ti = {dti:.2f} eV, Schottky dE_Ti + 2 E_VO = {dti + 2*ev:+.2f} eV (must be clearly > 0)")
        print("   one-temperature (all frozen at anneal T):")
        for nme, dmu in C.conds:
            T = 1373 if "1100" in nme else 1173
            r = [M.sigma(M.solve(x, dmu, T, dti, ev)[0]) for x in (0.0, 0.05, 0.10)]
            print(f"     {nme:32s} pristine {r[0]:8.1e} | Ta 5% {r[1]:8.1e} | Ta 10% {r[2]:8.1e} S/cm   gain(5%) x{r[1]/r[0]:.1e}")
        print("   two-temperature (V_Ti frozen at 900 C, V_O re-equilibrated down to 900 K):")
        for nme, p in (("air 900 C", 0.21), ("Ar 1e-5 900 C", 1e-5), ("5% H2 900 C", None)):
            mo = (lambda TT, pp: C.mu(TT, C.p_H2(TT))) if p is None else None
            r = [M.sigma(M.solve2(x, 1173, 900, p or 1.0, dti, ev, mu_of=mo)[0]) for x in (0.0, 0.05, 0.10)]
            print(f"     {nme:32s} pristine {r[0]:8.1e} | Ta 5% {r[1]:8.1e} | Ta 10% {r[2]:8.1e} S/cm   gain(5%) x{r[1]/r[0]:.1e}")
    print("\nMeasured references: pristine air-made ~1e-9 S/cm; pristine 5% H2 900 C 1 h: 13.3 S/cm (Voskanyan 2022); Ar 1400 C: delta = 0.16.")

# --- Calibration of the O-vacancy quench temperature (added 2026-12-05) ---
# The two-temperature model has one free parameter, the temperature T_q at which O vacancies stop refilling on cooling (O diffusion is fast).
# Fix it so that air-made pristine (900 C anneal) gives the measured ~1e-9 S/cm, then report Ta vs pristine at that T_q. This is a calibration, stated as such.
def calibrate_Tq(E_VO, dE_Ti, target=1e-9, T_a=1173, p=0.21):
    lo, hi = 300.0, 1173.0
    for _ in range(60):
        m = 0.5 * (lo + hi); s = M.sigma(M.solve2(0.0, T_a, m, p, dE_Ti, E_VO)[0])
        if s > target: hi = m
        else: lo = m
    return 0.5 * (lo + hi)
if __name__ == "__main__":
    ev = best_EVO()
    if ev:
        E_raw = ev[0]
        print("\nQuench-temperature calibration (air-made pristine = 1e-9 S/cm):")
        for lab, a_ti, a_vo in (("+pol", C.POL, -2*0.116), ("+pol+O2", C.POL - C.O2C, -2*0.116 + 0.68)):
            Tq = calibrate_Tq(E_raw + a_vo, C.dE0 + a_ti)
            row = []
            for nme, p in (("air", 0.21), ("Ar 1e-5", 1e-5), ("5% H2", None)):
                mo = (lambda TT, pp: C.mu(TT, C.p_H2(TT))) if p is None else None
                s = [M.sigma(M.solve2(x, 1173, Tq, p or 1.0, C.dE0 + a_ti, E_raw + a_vo, mu_of=mo)[0]) for x in (0.0, 0.01, 0.05)]
                row.append(f"{nme}: pristine {s[0]:.1e}, Ta1% {s[1]:.1e}, Ta5% {s[2]:.1e} (x{s[1]/s[0]:.0e})")
            print(f"  [{lab}] T_q = {Tq:.0f} K | " + " | ".join(row))
