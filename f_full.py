# Fluorine full comparison (added 2026-12-06, Claude). Dev's rule (2026-12-06): fluorine is kept only if it is FOR SURE better than Ta and pristine;
# otherwise drop it and return to Ta. All sims done by Sunday 2026-12-13.
# Criteria fixed BEFORE any F result:
#   1. free electron: E(near) - E(far) > -0.03 eV in the binding test (same rule as Ta), seeded site keeps the spin (|m| > 0.3).
#   2. survives the furnace at least as well as Ta: dE_F >= dE_Ta (same reaction D + O2 -> C + TiO2, same corrections) -> checked after the relaxes.
#   3. more conductivity than Ta at the same capacity cost (F costs ~3.7x less capacity per electron) and >> pristine.
# This script: waits for F QUICK COMPLETE; applies criterion 1; if it passes, relaxes D_F and C_F (vacancy at the Ti NEAREST the F, like Ta's lowest site; changed 2026-12-06 before any F result).
import re, time, subprocess, ta_ti_sc as T, f_comp
RY = 13.605693
def last(n, pat): return re.findall(pat, open(n + ".out", errors="ignore").read(), re.M)
def E(n):
    e = last(n, r"^!\s+total energy\s+=\s+(-[\d.]+)")
    if e: return float(e[-1])
    import os; assert os.path.exists(n + ".accepted"), n   # stalled-but-settled run: last SCF total energy (documented in RESULTS)
    return float(last(n, r"^\s+total energy\s+=\s+(-[\d.]+)")[-1])
def seed_moment(n, site):
    blk = open(n + ".out", errors="ignore").read().split("=================== HUBBARD OCCUPATIONS ===================")[-1]
    m = {int(a): float(u) - float(d) for a, u, d in re.findall(r"Tr\[ns\(\s*(\d+)\)\] \(up, down, total\) =\s+([\d.]+)\s+([\d.]+)", blk)}
    return m.get(site, 0.0)
if __name__ == "__main__":
    log = lambda: open("ta_ti.log").read()
    while "F QUICK COMPLETE" not in log() or "VAC SITE RELAX COMPLETE" not in log() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    line = [l for l in log().split("\n") if "F screen:" in l][-1]
    Es = {int(a): float(b) for a, b in re.findall(r"O(\d+) (-[\d.]+)", line)}; order = sorted(Es, key=Es.get); o2 = order[1]
    best = int(re.search(r"F at O(\d+)", line).group(1)); n, far = map(int, re.findall(r"Nb(\d+)", line.split("binding test")[1])[:2])
    dE = (E(f"scf_F{best}_nn{n}") - E(f"scf_F{best}_nn{far}")) * RY
    mn, mf = seed_moment(f"scf_F{best}_nn{n}", n), seed_moment(f"scf_F{best}_nn{far}", far)
    ok = dE > -0.03 and abs(mn) > 0.3 and abs(mf) > 0.3
    T.log(f"F binding: E(near Nb{n}) - E(far Nb{far}) = {dE:+.3f} eV; seed moments {mn:.2f}/{mf:.2f} -> criterion 1 {'PASS' if ok else 'FAIL'}")
    if ok:
        T.run("relax_comp_D_F", lambda: f_comp.build(best, o2=o2)[0])
        T.run("relax_comp_C_F", lambda: f_comp.build(best, vac="near", name="C_F", o2=o2)[0])
    T.log("F FULL COMPLETE" + ("" if ok else " (skipped: criterion 1 failed -> back to Ta)"))
