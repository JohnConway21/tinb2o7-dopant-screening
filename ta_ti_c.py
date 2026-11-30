# Step C of the 90-atom Ta-on-Ti plan (RESULTS.md 2026-11-30): neutral 721 e, polaron seeded on an Nb9-type site.
# Geometry = relaxed ionized geometry (A) + pristine polaron displacement (polaron - relaxed pristine neutral), optionally moved one copy.
# Builds only. NOT run until step B has been checked. Usage: python ta_ti_c.py [--dry]  (--dry uses A's latest positions, writes nothing)
import sys, re, numpy as np
import pipeline_relaxed_ref as P, ta_ti_sc as T
def wrap(d): return d - np.round(d)
def displacement(shift):
    L = open("pristine_polaron_final_positions.txt").read().splitlines()[1:91]
    pol = np.array([[float(x) for x in l.split()[1:4]] for l in L]); d = wrap(pol - P.final_positions("relax_pristine_neutral_sc")[1])
    assert np.abs(d).max() < 0.05, np.abs(d).max()
    return np.roll(d, 30, axis=0) if shift else d           # atom i -> i+30 (copy with the polaron on Nb39)
def build(site, fA):
    d = displacement(site == 39); f = (fA + d) % 1.0
    s = T.in_A()                                            # labels/species/U with Ta on atom 1
    s = s.replace("prefix = 'TaTi_ion_sc'", f"prefix = 'TaTi_e_sc_seed{site}'").replace("  tot_charge = 1,\n", "")
    s = s.replace("ntyp = 4,", "ntyp = 5,\n  nspin = 2,\n  starting_magnetization(5) = 0.5,\n  tot_magnetization = 1,")
    s = s.replace(T.TA, T.TA + "  NbS 92.9064 Nb.pbe-spn-kjpaw_psl.1.0.0.UPF\n").replace("U Ta-5d 3.1\n", "U Ta-5d 3.1\nU NbS-4d 5.2\n")
    s = s.replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6").replace('ion_dynamics = "bfgs",', 'ion_dynamics = "bfgs",\n  upscale = 1,')
    s = s.replace("  verbosity = 'high',", "  verbosity = 'high',\n  forc_conv_thr = 3.0d-3,\n  etot_conv_thr = 3.0d-4,")
    h, at, t = P.split_pos(s); lab = [a[0] for a in at]; assert lab[site - 1] == "Nb" and lab[0] == "Ta"; lab[site - 1] = "NbS"
    for k in ("ntyp = 5", "NbS 92.9064", "U NbS-4d 5.2", "upscale = 1", "conv_thr = 1.0d-6", "forc_conv_thr"): assert k in h, k
    assert "tot_charge" not in h
    return P.join_pos(h, lab, f, t)
if __name__ == "__main__":
    if "--dry" in sys.argv:
        t = open(P.cur("relax_TaTi_ion_sc") + ".out", errors="ignore").read(); b = t.split("ATOMIC_POSITIONS (crystal)\n")[-1].splitlines()[:90]
        fA = np.array([[float(x) for x in l.split()[1:4]] for l in b])
    else: fA = P.final_positions("relax_TaTi_ion_sc")[1]
    for site in (9, 39):
        s = build(site, fA)
        if "--dry" not in sys.argv: open(f"relax_TaTi_e_sc_seed{site}.in", "x").write(s)
        c = P.cell_of(s); f = P.split_pos(s); X = np.array([[float(x) for x in a[1:4]] for a in f[1]])
        def mind(i): return sorted((np.linalg.norm(wrap(X[j] - X[i]) @ c), f[1][j][0]) for j in range(90) if j != i)
        print(site, "nearest to seed:", [(round(a, 3), l) for a, l in mind(site - 1)[:6]], "Ta-seed distance", round(np.linalg.norm(wrap(X[0] - X[site - 1]) @ c), 2), "min any:", round(min(mind(i)[0][0] for i in range(90)), 3))
