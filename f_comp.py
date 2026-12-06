# Fluorine compensation cells (added 2026-12-06, Claude). Mirror of comp.py for Ta:
#   D_F = 90-atom relaxed pristine with 4 O -> F (4 donor electrons, 724 e), nspin 1, relaxed.
#   C_F = D_F minus one Ti (Ti vacancy takes the 4 electrons), 89 atoms, 712 e... (720 + 4 - 12 = 712), relaxed.
#   Reaction D_F + O2 -> C_F + TiO2 (same as Ta, same references and corrections) -> compare dE_F with dE_Ta = -5.29 eV raw.
# F type = lowest site from f_screen (O12/O16/O26 class); the 4 F are that site in the 3 copies (o, o+30, o+60) plus one more O of the
# same class chosen farthest from the others. Vacancy site: the lowest from the Ti-vacancy screen (default 2 = same as Ta's C, for like-for-like).
import sys, numpy as np, pipeline_relaxed_ref as P
F_SPECIES = "  F   18.9984 F.pbe-n-kjpaw_psl.1.0.0.UPF\n"
def sites_for(o, o2=None):
    s = P.neutral_relax_input(P.final_positions("relax_pristine_neutral_sc")[1], "tmp"); cell = P.cell_of(s)
    f = np.array(P.final_positions("relax_pristine_neutral_sc")[1]); lab = [a[0] for a in P.split_pos(s)[1]]
    base = [o, (o - 1 + 30) % 90 + 1, (o - 1 + 60) % 90 + 1]
    def dmin(k): return min(np.linalg.norm(((f[k-1] - f[b-1]) - np.round(f[k-1] - f[b-1])) @ cell) for b in base)
    # same-class O in copy 1: equivalent by the 30-atom basis are only k, k+30, k+60, so take the O with the same neighbour types farthest away
    if o2:   # second-best O class from the F screen: its copy farthest from the three F already placed
        cand = [(o2 - 1 + c) % 90 + 1 for c in (0, 30, 60)]
    else:
        cand = [k for k in range(1, 91) if lab[k-1] == "O" and k not in base]
    return base + [max(cand, key=dmin)]
def nearest_ti(fsites):
    """Ti site closest to the F set (sum of distances), the analogue of Ta's site 1: the V_Ti prefers to sit next to the donors."""
    s = P.neutral_relax_input(P.final_positions("relax_pristine_neutral_sc")[1], "tmp"); cell = P.cell_of(s)
    f = np.array(P.final_positions("relax_pristine_neutral_sc")[1]); lab = [a[0] for a in P.split_pos(s)[1]]
    d = lambda i, j: np.linalg.norm(((f[i-1] - f[j-1]) - np.round(f[i-1] - f[j-1])) @ cell)
    return min((k for k in range(1, 91) if lab[k-1] == "Ti"), key=lambda k: sorted(d(k, x) for x in fsites)[0] + 0.01 * sum(d(k, x) for x in fsites))
def build(o, vac=None, name="D_F", o2=None):
    f = P.final_positions("relax_pristine_neutral_sc")[1]
    s = P.neutral_relax_input(f, "comp_" + name)
    s = s.replace("ntyp = 3,", "ntyp = 4,").replace("  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n", "  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n" + F_SPECIES)
    lines = s.split("\n"); a0 = lines.index("ATOMIC_POSITIONS crystal"); fs = sites_for(o, o2)
    for k in fs: assert lines[a0 + k].split()[0] == "O"; lines[a0 + k] = "  F " + lines[a0 + k].split(None, 1)[1]
    if vac == "near": vac = nearest_ti(fs)
    if vac:
        assert lines[a0 + vac].split()[0] == "Ti"; del lines[a0 + vac]
    s = "\n".join(lines)
    if vac: s = s.replace("nat = 90,", "nat = 89,")
    assert s.count("\n  F ") == 5 and "ntyp = 4," in s and "nspin" not in s
    return s, fs
if __name__ == "__main__":
    o = int(sys.argv[1]); s, fs = build(o); print("F sites", fs); s2, _ = build(o, vac=2, name="C_F"); print("C_F nat 89:", "nat = 89," in s2)
