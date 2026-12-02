# Polaron hopping barrier estimate (added 2026-12-02, Claude as delegated researcher).
# Hop: electron on Nb9 -> equivalent Nb39 (3.83 A, nearest equivalent site, one cell along b).
# Method: linear interpolation between the two relaxed polaron geometries; single SCF at the midpoint.
# For the pristine path the two ends are symmetry copies, so the midpoint is the top of the linear path
# and E(mid) - E(end) is an UPPER BOUND on the adiabatic hop barrier (standard LIP estimate).
# Spin seed on both 9 and 39 (equal), tot_magnetization 1, same cutoffs/U/smearing as the endpoints.
# Usage: python hop_mid.py pristine   -> scf_hop_pristine_mid.in
#        python hop_mid.py tati       -> scf_hop_TaTi_mid.in (needs seed9 + seed39 relaxes converged)
import sys, numpy as np, re
import pipeline_relaxed_ref as R

def wrap(d): return d - np.round(d)

def final(name):
    # converged relax: final coordinates. Relax stopped by decision (NAME.accepted): last printed geometry.
    t = open(name + ".out", errors="ignore").read()
    if "bfgs converged" in t:
        blk = t.split("Begin final coordinates")[1].split("End final coordinates")[0]
    else:
        import os; assert os.path.exists(name + ".accepted"), name
        blk = "ATOMIC_POSITIONS (crystal)\n" + t.split("ATOMIC_POSITIONS (crystal)\n")[-1]
    L = blk.split("ATOMIC_POSITIONS (crystal)\n")[1].strip().splitlines()[:90]
    return np.array([[float(x) for x in l.split()[1:4]] for l in L])

def build(template, A, B, prefix_old, prefix_new, seedspec):
    s = open(template).read()
    s = s.replace("calculation = 'relax'", "calculation = 'scf'").replace(f"prefix = '{prefix_old}'", f"prefix = '{prefix_new}'")
    s = s.replace("  restart_mode = 'restart',\n", "")
    s = re.sub(r"(?<![a-z_])conv_thr = [^,]+,", "conv_thr = 1.0d-6,", s)
    M = (A + 0.5 * wrap(B - A)) % 1.0
    head, at, tail = R.split_pos(s); labels = [a[0] for a in at]
    for i in range(90):
        if labels[i] == seedspec: labels[i] = "Nb"
    assert labels[8] == "Nb" and labels[38] == "Nb"; labels[8] = labels[38] = seedspec
    assert prefix_new in head and "calculation = 'scf'" in head and "conv_thr = 1.0d-6" in head
    return R.join_pos(head, labels, M, tail)

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "pristine":
        L = open("pristine_polaron_final_positions.txt").read().splitlines()[1:91]
        P = np.array([[float(x) for x in l.split()[1:4]] for l in L])
        Q = np.empty_like(P)
        for c in range(3):
            Q[((c + 1) % 3) * 30:((c + 1) % 3) * 30 + 30] = P[c * 30:c * 30 + 30] - np.array([0, 1 / 3, 0])
        Q %= 1.0
        out = build("relax_pristine_e_sc_seed9_r3.in", P, Q, "pristine_e_sc_seed9_r3", "hop_pristine_mid", "Nb9")
        open("scf_hop_pristine_mid.in", "w").write(out)
    elif which == "tati":
        A, B = final("relax_TaTi_e_sc_seed9"), final("relax_TaTi_e_sc_seed39")
        tpl = open("relax_TaTi_e_sc_seed9.in").read()
        old = re.search(r"prefix = '([^']+)'", tpl).group(1)
        out = build("relax_TaTi_e_sc_seed9.in", A, B, old, "hop_TaTi_mid", "NbS")
        open("scf_hop_TaTi_mid.in", "w").write(out)
    print("built", which)
