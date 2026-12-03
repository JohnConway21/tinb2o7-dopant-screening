# Nearest-neighbour binding check (2026-12-02, Claude as delegated researcher).
# Is the donor electron bound when it sits on the Nb closest to Ta (Nb5, 3.3 A)? Compare with the same crystallographic
# site in a Ta-free copy (Nb35 = Nb5 + one cell along b). Same settings as relax_TaTi_e_sc_seed9 (neutral, 721 e,
# tot_magnetization 1, conv_thr 1e-6, forc 3e-3, etot 3e-4). Start: step-A geometry (relax_TaTi_ion_sc final) with the
# six O around the site pushed 0.10 A outward (seed_push, as in the original protocol) and spin seeded on that site.
# Usage: python ta_ti_nn.py 5   /   python ta_ti_nn.py 35
import sys, re, numpy as np
import pipeline_relaxed_ref as P, hop_mid as H
site = int(sys.argv[1])
s = open("relax_TaTi_e_sc_seed9.in").read()
old = re.search(r"prefix = '([^']+)'", s).group(1)
s = s.replace(f"prefix = '{old}'", f"prefix = 'TaTi_e_sc_nn{site}'").replace("  restart_mode = 'restart',\n", "")
A = H.final("relax_TaTi_ion_sc")
f = P.seed_push(s, A, site=site)
head, at, tail = P.split_pos(s); lab = [a[0] for a in at]
lab = ["Nb" if x == "NbS" else x for x in lab]; assert lab[site - 1] == "Nb" and lab[0] == "Ta"; lab[site - 1] = "NbS"
out = P.join_pos(head, lab, f, tail)
assert f"TaTi_e_sc_nn{site}" in out and "calculation = 'relax'" in out
open(f"relax_TaTi_e_sc_nn{site}.in", "w").write(out); print("built", site)
