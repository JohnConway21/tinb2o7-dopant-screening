# Robustness of "Ta-doped beats pristine made the same way" (added 2026-12-05, Claude). No pw.x.
# Uses the latest E(D) from relax_comp_D* (an UPPER bound on E(D) while still relaxing -> dE is a LOWER bound -> pessimistic for Ta).
# Varies every uncertain input over its stated range and reports the worst / best Ta-doped conductivity per synthesis condition.
import itertools, numpy as np, comp_analysis as C
ED, info = C.last_E("relax_comp_D")
dE0 = (C.EC + C.E_TiO2 - ED - C.E_O2) * C.RY
print(f"E(D) = {ED:.8f} Ry from {info[1]} ({'final' if info[0] else 'still relaxing: pessimistic bound'}); dE0 raw {dE0:+.2f} eV")
POLS = (0.0, 4 * 0.101, 4 * 0.116, 4 * 0.135)        # no polaron gain / Griffith 0.101 / ours Ta 0.116 / ours pristine 0.135 eV per e
O2CS = (0.0, 1.36)                                     # no O2 correction / Wang-Ceder
MUS = (1.6e-3 / 3, 1.6e-3, 1.6e-3 * 3)                 # mobility factor-3 band (geometric factor, isotropic average)
XS = (0.01, 0.05, 0.10)
DSHIFT = (-0.5, 0.0, 0.5)                              # extra +-0.5 eV on dE: supercell size, U, k-mesh, heavy-doping cell
PRISTINE = {"air, 900 C": 1e-9, "air, 1100 C": 1e-9, "Ar (pO2 1e-5 atm), 900 C": 1e-9, "5% H2/Ar (H2O/H2 1e-3), 900 C": 13.3}
rows = []
for nme, m in C.conds:
    T = 1373 if "1100" in nme else 1173
    for x in XS:
        s = [C.surviving(dE0 + p - o + d - 2 * m, x=x, T=T) * x * 7.32e21 * 1.602e-19 * mu
             for p, o, mu, d in itertools.product(POLS, O2CS, MUS, DSHIFT)]
        rows.append((nme, x, min(s), float(np.median(s)), max(s)))
        print(f"{nme:32s} x={x:.2f}  Ta-doped sigma min {min(s):8.1e}  median {np.median(s):8.1e}  max {max(s):8.1e}  | pristine same condition {PRISTINE[nme]:.0e}"
              f"  -> worst-case gain x{min(s)/PRISTINE[nme]:.0e}" if 'H2' not in nme else
              f"{nme:32s} x={x:.2f}  Ta electrons sigma min {min(s):8.1e} median {np.median(s):8.1e} max {max(s):8.1e} (added on top of O-vacancy electrons)")
np.save("sensitivity_rows.npy", np.array(rows, dtype=object), allow_pickle=True)
