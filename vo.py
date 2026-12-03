# Oxygen-vacancy reference (added 2026-12-03, Claude as delegated researcher). Queued AFTER the compensation check.
# Why: the preliminary compensation estimate (comp_analysis.py) says Ta's electrons survive only under strongly reducing
# synthesis (dmu_O below about -2.7 to -3.4 eV). Under such conditions O vacancies also form and donate electrons by themselves
# (H2-reduced TNO: ~10 orders higher conductivity, Voskanyan 2022). To know what Ta adds beyond plain reduction we need
#   E_f(V_O, neutral) = E(VO) + E(O2)/2 + dmu_O - E(P)
# and compare it with the Ta compensation crossover (window where Ta electrons survive but few V_O form).
# Steps (one pw.x at a time, via ta_ti_sc.run, same cutoffs/U/k/smearing/pseudopotentials as every other run):
#   1 screen: unrelaxed SCF with one O removed, nspin 1 (like comp D), three 2-fold O types in copy 1 of the relaxed pristine cell:
#       O12 (Nb-Nb), O16 (Ti-Nb), O26 (Ti-Ti)   [2-fold O break fewest bonds; usual lowest-energy vacancy sites]
#   2 relax the lowest of the three (relaxed E_f is what is reported; unrelaxed values only rank the sites).
# Waits for 'COMP D COMPLETE' in ta_ti.log and no pw.x running. Limits: one cell, three sites, neutral vacancy only.
import re, time, subprocess, ta_ti_sc as T, pipeline_relaxed_ref as P
SITES = (12, 16, 26)

def build(o, calc):
    f = P.final_positions("relax_pristine_neutral_sc")[1]
    s = P.neutral_relax_input(f, f"vo{o}_{calc}")
    if calc == "scf":
        s = s.replace("calculation = 'relax'", "calculation = 'scf'").replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6")
    lines = s.split("\n"); a0 = lines.index("ATOMIC_POSITIONS crystal")
    assert lines[a0 + o].split()[0] == "O"; del lines[a0 + o]
    s = "\n".join(lines).replace("nat = 90,", "nat = 89,")
    assert "nat = 89," in s and f"vo{o}_{calc}" in s and "nspin" not in s
    return s

def energy(name):
    t = open(P.cur(name) + ".out", errors="ignore").read()
    return float(re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", t, re.M)[-1])

if __name__ == "__main__":
    while "COMP D COMPLETE" not in open("ta_ti.log").read() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    for o in SITES: T.run(f"scf_vo{o}", lambda o=o: build(o, "scf"))
    E = {o: energy(f"scf_vo{o}") for o in SITES}; best = min(E, key=E.get)
    T.log("VO screen: " + ", ".join(f"O{o} {E[o]:.6f}" for o in SITES) + f" -> relax O{best}")
    T.run(f"relax_vo{best}", lambda: build(best, "relax")); T.log("VO COMPLETE")
