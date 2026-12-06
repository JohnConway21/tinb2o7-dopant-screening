# Fluorine electron-binding test (added 2026-12-06, Claude). Same idea as the Ta NN screen (nn5 vs nn35):
# neutral 90-atom cell with one F on an O site (721 e), spin-polarized (tot_magnetization 1), electron seeded on a chosen Nb by an NbS species
# (starting magnetization 0.5) and its six anion neighbours pushed 0.10 A outward. Two SCFs at identical recipes:
#   near = the Nb closest to F;  far = the same crystallographic Nb one supercell copy along b (index + 30).
# Rule (same as for Ta, fixed beforehand): both localized and |E(near) - E(far)| < 0.03 eV -> F does not bind its electron (free, like Ta);
# near lower by > 0.03 eV -> bound (bad). Geometry: relaxed pristine positions with F substituted (unrelaxed), so near/far are like for like.
import sys, re, itertools, numpy as np, pipeline_relaxed_ref as P
TEMPLATE = "scf_pristine_e_sc_spin_rlx.in"
def build(o, n, tag):
    s = open(TEMPLATE).read()
    s = s.replace("prefix = 'pristine_e_sc_spin_rlx'", f"prefix = 'F{o}_nn{n}'").replace("  tot_charge = -1,\n", "").replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6")
    s = s.replace("ntyp = 3,", "ntyp = 5,").replace("  tot_magnetization = 1,", "  starting_magnetization(5) = 0.5,\n  tot_magnetization = 1,")
    s = s.replace("  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n", "  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n  F   18.9984 F.pbe-n-kjpaw_psl.1.0.0.UPF\n  NbS 92.9064 Nb.pbe-spn-kjpaw_psl.1.0.0.UPF\n")
    s = s.replace("U Nb-4d 5.2\n", "U Nb-4d 5.2\nU NbS-4d 5.2\n")
    f = np.array(P.final_positions("relax_pristine_neutral_sc")[1]); cell = P.cell_of(s)
    head, at, tail = P.split_pos(s); lab = [a[0] for a in at]
    assert lab[o - 1] == "O" and lab[n - 1] == "Nb"; lab[o - 1] = "F"; lab[n - 1] = "NbS"
    c0 = f[n - 1] @ cell; moved = 0
    for j in range(len(lab)):
        if lab[j] not in ("O", "F"): continue
        for t in itertools.product([-1, 0, 1], repeat=3):
            r = (f[j] + np.array(t)) @ cell; d = np.linalg.norm(r - c0)
            if d < 2.5: f[j] = (r + 0.10 * (r - c0) / d) @ np.linalg.inv(cell) - np.array(t); moved += 1
    assert moved == 6, moved
    out = P.join_pos(head, lab, f, tail)
    assert "tot_charge" not in out and "ntyp = 5," in out and "U NbS-4d 5.2" in out and f"F{o}_nn{n}" in out
    open(f"scf_F{o}_nn{n}.in", "w").write(out); return out
def near_far(o):
    s = open(TEMPLATE).read(); cell = P.cell_of(s); f = np.array(P.final_positions("relax_pristine_neutral_sc")[1])
    lab = [a[0] for a in P.split_pos(s)[1]]
    def dist(i, j): d = f[i] - f[j]; d -= np.round(d); return np.linalg.norm(d @ cell)
    nb = sorted((dist(o - 1, k), k + 1) for k in range(90) if lab[k] == "Nb")
    n = nb[0][1]; far = max(((n - 1 + c) % 90 + 1 for c in (30, 60)), key=lambda k: dist(o - 1, k - 1))   # farthest copy of the same site
    return n, far, nb[0][0], dist(o - 1, far - 1)
if __name__ == "__main__":
    o = int(sys.argv[1]); n, far, dn, dfar = near_far(o)
    print(f"F at O{o}: near Nb{n} ({dn:.2f} A), far Nb{far} ({dfar:.2f} A)")
    if len(sys.argv) > 2 and sys.argv[2] == "build":
        build(o, n, "near"); build(o, far, "far"); print("built", f"scf_F{o}_nn{n}.in", f"scf_F{o}_nn{far}.in")
