# 2026-12-06: waits for F QUICK COMPLETE; runs BEFORE the F full relaxes (Ta's final number is the fallback and must be done by Dec 13).
# Relax the Ti vacancy at the sites chosen by the REVISED rule (RESULTS 2026-12-06 10:0x), after "VAC SITE SCREEN COMPLETE". Added 2026-12-06, Claude.
# Rule (fixed before sites 1 and 32 were known): relax site 1 unless E_unrel(1) > E_unrel(2) + 1 eV; relax site 32 if E_unrel(32) < E_unrel(2).
# Same settings and geometry recipe as relax_comp_C (comp.tno(True)), prefix comp_Cv<site>; accept_watch.sh's 1 mRy stop rule covers relax_comp_C*.
import re, time, subprocess, ta_ti_sc as T, comp as Cm
RY = 13.605693
def E(n): return float(re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", open(n + ".out", errors="ignore").read(), re.M)[-1])
def build(v):
    Cm.VAC = v; s = Cm.tno(True).replace("prefix = 'comp_C'", f"prefix = 'comp_Cv{v}'")
    assert f"prefix = 'comp_Cv{v}'" in s and "calculation = 'relax'" in s and "nat = 89," in s; return s
if __name__ == "__main__":
    while "VAC SITE SCREEN COMPLETE" not in open("ta_ti.log").read() or "F QUICK COMPLETE" not in open("ta_ti.log").read() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    e2, e1, e32 = E("scf_compv2"), E("scf_compv1"), E("scf_compv32")
    d1, d32 = (e1 - e2) * RY, (e32 - e2) * RY
    todo = ([1] if d1 <= 1.0 else [])   # 2026-12-06: site 32 (-0.41 eV, 1.2 eV above site 1) deferred to after the F full runs because of the Dec 13 deadline
    T.log(f"VAC SITE rule: site1 {d1:+.3f} eV, site32 {d32:+.3f} eV vs site2 (unrelaxed) -> relax {todo or 'none'}")
    for v in todo: T.run(f"relax_comp_Cv{v}", lambda v=v: build(v))
    T.log("VAC SITE RELAX COMPLETE")
