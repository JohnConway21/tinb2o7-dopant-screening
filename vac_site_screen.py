# Ti-vacancy SITE check for the compensation cell (added 2026-12-05, Claude). Runs after "V SCREEN COMPLETE" with no pw.x running.
# Why: relax_comp_C put the Ti vacancy at site 2, the Ti site FARTHEST from the 4 Ta (5.17 A); it was never compared with other sites.
# Vacancies usually prefer to sit next to donors (V_Ti is negative, Ta_Ti positive), so the true compensation may be stronger.
# Prediction stated before running: the site nearest Ta (site 1, 3.65 A) is lower than site 2 by 0.1-0.5 eV (unrelaxed).
# Protocol: unrelaxed SCF, nspin 1, conv_thr 1e-6, same starting geometry as relax_comp_C/D (relaxed pristine positions, Ta substituted),
# vacancy at site 2 (reference), 1 (3.65 A from Ta) and 32 (4.80 A). Sites 31/62 are distance-equivalent to 1/32. One pw.x at a time via ta_ti_sc.run.
# Decision rule: if a site is lower than site 2 by > 0.1 eV, relax it (relax_comp_Cv<site>) with the same 1 mRy stop rule and recompute dE.
import time, subprocess, ta_ti_sc as T, comp as Cm
SITES = (2, 1, 32)
def build(v):
    Cm.VAC = v; s = Cm.tno(True)
    s = s.replace("calculation = 'relax'", "calculation = 'scf'").replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6")
    s = s.replace("prefix = 'comp_C'", f"prefix = 'compv{v}'")
    assert "calculation = 'scf'" in s and "conv_thr = 1.0d-6" in s and f"prefix = 'compv{v}'" in s and "nat = 89," in s
    return s
if __name__ == "__main__":
    while "V SCREEN COMPLETE" not in open("ta_ti.log").read() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    for v in SITES: T.run(f"scf_compv{v}", lambda v=v: build(v))
    T.log("VAC SITE SCREEN COMPLETE")
