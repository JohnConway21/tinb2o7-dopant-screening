# Fluorine (F on O) site screen in the 90-atom cell (added 2026-12-06, Claude; Dev chose "study fluorine vs Ta").
# Why F: an anion donor (F- for O2-) gives one electron; F has no d orbitals, so the electron cannot stay on the dopant the way it does for W/Mo/V;
# F adds almost no mass and removes no Ti redox couple (capacity cost ~ only the pre-filled state). Literature: TiNb2O6F made in one patent (US 12,559,430),
# no peer-reviewed study of its electrons or of compensation.
# Step 1 (this script): unrelaxed SCF, nspin 1 (electron delocalized, like comp D and the V_O screen), F replacing the 2-fold O at sites 12 (Nb-Nb), 16 (Nb-Ti),
#   26 (Ti-Ti), same relaxed pristine geometry, cutoffs, U, k, smearing. Ranks F site preference. 721 electrons.
# Runs after "VAC SITE SCREEN COMPLETE", one pw.x at a time (ta_ti_sc.run). Logs "F SCREEN COMPLETE".
import time, subprocess, ta_ti_sc as T, pipeline_relaxed_ref as P
SITES = (12, 16, 26)
F_SPECIES = "  F   18.9984 F.pbe-n-kjpaw_psl.1.0.0.UPF\n"
def build(o):
    f = P.final_positions("relax_pristine_neutral_sc")[1]
    s = P.neutral_relax_input(f, f"F{o}_scf")
    s = s.replace("calculation = 'relax'", "calculation = 'scf'").replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6")
    s = s.replace("ntyp = 3,", "ntyp = 4,").replace("  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n", "  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n" + F_SPECIES)
    lines = s.split("\n"); a0 = lines.index("ATOMIC_POSITIONS crystal")
    assert lines[a0 + o].split()[0] == "O"; lines[a0 + o] = "  F " + lines[a0 + o].split(None, 1)[1]
    s = "\n".join(lines)
    assert "ntyp = 4," in s and F_SPECIES in s and "nspin" not in s and s.count("\n  F ") == 2 and f"F{o}_scf" in s
    return s
if __name__ == "__main__":
    while "VAC SITE SCREEN COMPLETE" not in open("ta_ti.log").read() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    for o in SITES: T.run(f"scf_F{o}", lambda o=o: build(o))
    import re, f_nn
    E = {o: float(re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", open(f"scf_F{o}.out").read(), re.M)[-1]) for o in SITES}
    best = min(E, key=E.get); n, far, dn, dfar = f_nn.near_far(best)
    T.log("F screen: " + ", ".join(f"O{o} {E[o]:.6f}" for o in SITES) + f" -> F at O{best}; binding test near Nb{n} ({dn:.2f} A) vs far Nb{far} ({dfar:.2f} A)")
    T.log("F SCREEN COMPLETE")
    # Step 2 (quick verification, Dev 2026-12-06): is the F electron bound next to F? Same rule as the Ta NN screen.
    for k in (n, far): T.run(f"scf_F{best}_nn{k}", lambda k=k: f_nn.build(best, k, ""))
    T.log("F QUICK COMPLETE")
