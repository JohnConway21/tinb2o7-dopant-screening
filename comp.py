# Compensation check (added 2026-12-03, Claude as delegated researcher).
# Question: do Ti vacancies form and eat the electrons that Ta donates?
#   Reaction:  D + O2  ->  C + TiO2(rutile)
#   D = 90-atom cell, Ta on Ti sites 3,33,61,63, neutral (4 donated electrons in the cell)
#   C = same + Ti vacancy at site 2 (89 atoms), neutral (4 donors fully compensated by V_Ti, no free electrons)
#   dE(mu_O) = E(C) + E(TiO2) - E(D) - 2*mu_O,  mu_O = E(O2)/2 + dmu_O
#   dE < 0 -> compensation favoured (donor electrons lost); dE > 0 -> electrons survive.
# Neutral cells only: no charged-defect corrections, no dielectric constant needed.
# D is run nspin=1 (electrons delocalized); localized-polaron energy gain (~0.12 eV/electron, computed) is added later as a correction.
# Same cutoffs/U/smearing/pseudopotentials as all other runs. Steps run one at a time via ta_ti_sc.run.
import numpy as np, ta_ti_sc as T, pipeline_relaxed_ref as P, sys
TA_SITES, VAC = (3, 33, 61, 63), 2

def tno(vac):
    f = P.final_positions("relax_pristine_neutral_sc")[1]
    s = P.neutral_relax_input(f, "comp_C" if vac else "comp_D")
    h, at, t = P.split_pos(s); lab = [a[0] for a in at]
    for k in TA_SITES: assert lab[k - 1] == "Ti"; lab[k - 1] = "Ta"
    tit = "  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n"
    h = h.replace("ntyp = 3,", "ntyp = 4,").replace(tit, tit + T.TA).replace("U Nb-4d 5.2\n", "U Nb-4d 5.2\nU Ta-5d 3.1\n")
    s = P.join_pos(h, lab, f, t)
    if vac:
        assert lab[VAC - 1] == "Ti"
        lines = s.split("\n"); a0 = lines.index("ATOMIC_POSITIONS crystal")
        del lines[a0 + VAC]; s = "\n".join(lines).replace("nat = 90,", "nat = 89,")
        assert "nat = 89," in s
    assert "ntyp = 4" in s and "U Ta-5d 3.1" in s and s.count("\n  Ta 0.") + s.count("\n  Ta 1.") == 4
    return s

def rutile():
    return f"""&CONTROL
  calculation = 'vc-relax',
  prefix = 'rutile',
  pseudo_dir = './pseudo',
  outdir = './tmp',
/
&SYSTEM
  ibrav = 6, celldm(1) = 8.6814, celldm(3) = 0.6441,
  nat = 6, ntyp = 2,
  ecutwfc = 60, ecutrho = 240,
  occupations = 'smearing', smearing = 'gaussian', degauss = 0.01,
/
&ELECTRONS
  conv_thr = 1.0d-9,
  mixing_beta = 0.3,
/
&IONS
/
&CELL
  cell_dofree = 'ibrav',
/
ATOMIC_SPECIES
  O   15.9994 O.pbe-n-kjpaw_psl.1.0.0.UPF
  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF
HUBBARD (ortho-atomic)
U Ti-3d 5.2
ATOMIC_POSITIONS crystal
  Ti 0.0 0.0 0.0
  Ti 0.5 0.5 0.5
  O  0.3048 0.3048 0.0
  O  0.6952 0.6952 0.0
  O  0.8048 0.1952 0.5
  O  0.1952 0.8048 0.5
K_POINTS automatic
  6 6 9 0 0 0
"""

def rutile_scf():
    # relax_rutile converged (bfgs) but pw.x segfaulted at the automatic final SCF; redo the SCF at the final cell
    s = rutile().replace("calculation = 'vc-relax'", "calculation = 'scf'").replace("prefix = 'rutile'", "prefix = 'rutile_scf'")
    s = s.replace("celldm(1) = 8.6814, celldm(3) = 0.6441", "celldm(1) = 8.774124, celldm(3) = 0.651759")
    s = s.replace("O  0.3048 0.3048 0.0\n  O  0.6952 0.6952 0.0\n  O  0.8048 0.1952 0.5\n  O  0.1952 0.8048 0.5",
                  "O  0.3057323945 0.3057323945 0.0\n  O  0.6942676055 0.6942676055 0.0\n  O  0.8057323945 0.1942676055 0.5\n  O  0.1942676055 0.8057323945 0.5")
    assert "8.774124" in s and "0.3057323945" in s and "'scf'" in s
    return s

def o2():
    return """&CONTROL
  calculation = 'relax',
  prefix = 'o2',
  pseudo_dir = './pseudo',
  outdir = './tmp',
/
&SYSTEM
  ibrav = 1, celldm(1) = 22.0,
  nat = 2, ntyp = 1,
  ecutwfc = 60, ecutrho = 240,
  nspin = 2, starting_magnetization(1) = 0.5, tot_magnetization = 2,
  occupations = 'smearing', smearing = 'gaussian', degauss = 0.01,
/
&ELECTRONS
  conv_thr = 1.0d-8,
  mixing_beta = 0.3,
/
&IONS
/
ATOMIC_SPECIES
  O   15.9994 O.pbe-n-kjpaw_psl.1.0.0.UPF
ATOMIC_POSITIONS angstrom
  O 0.0 0.0 0.0
  O 1.23 0.0 0.0
K_POINTS gamma
"""

if __name__ == "__main__":
    import time
    # rutile and O2 are small (minutes to ~1 h): allowed on battery when it is above 50%
    T.run("relax_rutile", rutile); T.log("COMP rutile COMPLETE")
    T.run("scf_rutile", rutile_scf); T.log("COMP rutile scf COMPLETE")
    T.run("relax_O2", o2); T.log("COMP O2 COMPLETE")
    # 90-atom relaxes: start on AC, or on battery if >= 50% (battery_guard requests a clean stop at 10%;
    # T.run resumes the stopped run with restart_mode once AC is back)
    import subprocess, re
    def pct(): return int(re.search(r"(\d+)%", subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout).group(1))
    while not (T.ac_ok() or pct() >= 50): time.sleep(120)
    T.run("relax_comp_C", lambda: tno(True)); T.log("COMP C COMPLETE")
    T.run("relax_comp_D", lambda: tno(False)); T.log("COMP D COMPLETE")
