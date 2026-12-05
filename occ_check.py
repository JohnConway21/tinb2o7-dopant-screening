# d-occupation check (2026-12-05, Claude): where do the 4 Ta electrons sit in the relaxed 4-Ta cell D? Compare final Hubbard Tr[ns] per atom with pristine P.
import re, sys
def final_occ(f):
    t = open(f, errors="ignore").read()
    blocks = t.split("=================== HUBBARD OCCUPATIONS ===================")
    last = blocks[-1]
    return {int(a): float(v) for a, v in re.findall(r"Tr\[ns\(\s*(\d+)\)\]\s*=\s*([\d.]+)", last)}
def labels(fin):
    s = open(fin).read().split("\n"); a0 = s.index("ATOMIC_POSITIONS crystal")
    out = []
    for l in s[a0 + 1:]:
        if not l.strip() or l.strip().startswith("K_POINTS") or l.strip().startswith("CELL"): break
        out.append(l.split()[0])
    return out
P, D = final_occ("relax_pristine_neutral_sc.out"), final_occ("relax_comp_D_r2.out")
lab = labels("relax_comp_D_r2.in")
tot = {}
for i in sorted(D):
    d = D[i] - P.get(i, float("nan")); tot.setdefault(lab[i-1], []).append(d)
for el, v in tot.items():
    print(f"{el}: {len(v)} atoms, sum of d-occupation change D - P = {sum(v):+.3f} e, max single {max(v):+.3f}")
print("Ta sites (D) vs Ti in P:", [f"{i}:{D[i]:.3f} (P Ti {P[i]:.3f})" for i in sorted(D) if lab[i-1] == "Ta"])
