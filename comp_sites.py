# Analysis for the Ti-vacancy SITE screen (added 2026-12-06, Claude). No pw.x.
# Unrelaxed SCF energies of the compensated cell with the vacancy at sites 2 (reference, = relax_comp_C site), 1 (3.65 A from Ta), 32 (4.80 A).
# Estimate of the relaxed reaction energy for site v: dE0(v) = dE0(site 2, relaxed) + [E_unrel(v) - E_unrel(2)]  (assumes similar relaxation energy;
# a site that is > 0.1 eV lower gets a real relax per the rule in vac_site_screen.py). Then the surviving-electron fraction in air/Ar at 900 C.
import re, os, comp_analysis as C
def E(n):
    if not os.path.exists(n + ".out"): return None
    e = re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", open(n + ".out", errors="ignore").read(), re.M)
    return float(e[-1]) if e else None
ref = E("scf_compv2")
if ref is None: raise SystemExit("scf_compv2 not done yet")
print(f"relaxation energy at site 2: E(relaxed C) - E(unrelaxed) = {(C.EC - ref) * C.RY:+.2f} eV")
for v, d in ((2, 5.17), (1, 3.65), (32, 4.80)):
    e = E(f"scf_compv{v}")
    if e is None: print(f"site {v}: not done"); continue
    shift = (e - ref) * C.RY; dE0 = C.dE0 + shift
    keep = [C.surviving(dE0 + a - 2 * C.conds[i][1], x=0.01) for i in (0, 2) for a in (C.POL, C.POL - C.O2C)]
    print(f"site {v} ({d} A from Ta): E_unrel - E_unrel(2) = {shift:+.3f} eV -> dE0 ~ {dE0:+.2f} eV; Ta 1 % kept: air {keep[1]:.1e}-{keep[0]:.1e}, Ar {keep[3]:.1e}-{keep[2]:.1e}"
          + ("  -> RELAX (rule: > 0.1 eV below site 2)" if shift < -0.1 else ""))
