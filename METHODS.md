> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Methods and parameters (for reproducibility; 2026-12-05)

All runs: Quantum ESPRESSO pw.x 7.5/7.6 (arm64 native build, MPI 3 × OpenMP 2), files in this repository (inputs *.in, outputs *.out).

| Setting | Value |
|---|---|
| Functional | PBE + U (Dudarev), Hubbard projectors ortho-atomic |
| U | Ti 3d 5.2 eV, Nb 4d 5.2 eV, Ta 5d 3.1 eV (Ta checked at 5.2 eV: same result) |
| Pseudopotentials | PAW, pslibrary 1.0.0: Ti.pbe-spn, Nb.pbe-spn, Ta.pbe-spn, O.pbe-n (kjpaw_psl) |
| Cutoffs | ecutwfc 60 Ry, ecutrho 240 Ry (Ta screen checked at 480 Ry: same result) |
| Occupations | Gaussian smearing, 0.01 Ry |
| SCF | conv_thr 1e-8 Ry (1e-6 for the unrelaxed O-vacancy site screen), mixing_beta 0.3 |
| Relaxation | BFGS, fixed cell, QE default thresholds; stop rule set beforehand: accept when one BFGS step lowers E by < 1 mRy (0.014 eV) |
| Screening cell | 30 atoms (Ti3Nb6O21), k-mesh 3×3×3, nspin 2, one dopant per cell |
| Main cell | 90 atoms (Ti9Nb18O63, 3 × the 30-atom cell), lattice vectors (Å): (9.0567, 0, 5.1604), (−2.4342, 11.2406, 0), (0, 0, 12.0739); k-mesh 2×1×2 |
| Polaron runs | nspin 2, tot_magnetization 1, electron localized by a small seeded distortion; delocalized reference without seed |
| Compensation cells | neutral: D = 4 Ta on Ti (724 e), C = D minus one Ti (712 e); nspin 1; references rutile TiO2 (relaxed + SCF) and O2 molecule (triplet) |
| O-vacancy cells | neutral, 89 atoms (714 e), three 2-fold O sites screened unrelaxed (O12 Nb–Nb, O16 Nb–Ti, O26 Ti–Ti), lowest relaxed |

**Derived quantities**
- Polaron trap depth: E(delocalized) − E(localized), same geometry protocol for pristine and Ta.
- Hop barrier: linear interpolation between neighbouring polaron geometries (upper bound). Attempt frequency from a two-parabola (Marcus) model of our own
  polaron distortion (λ = 4E_a, Σ m Δr² = 1.267 amu Å²) → ν = 13 THz.
- Mobility: μ = (a²ν/6kT) exp(−E_a/kT), a = 3.83 Å → 1.6e-3 cm²/Vs at 298 K. σ = n e μ, n = x · 7.32e21 cm⁻³.
- Compensation: ΔE(Δμ_O) = E(C) + E(TiO2) − E(D) − E(O2) − 2Δμ_O; corrections: polaron gain +4 × 0.116 eV, O2 overbinding −1.36 eV (Wang et al. 2006), shown with and without.
- O vacancy: E_f = E(V_O) + ½E(O2) + Δμ_O − E(pristine); corrections −2 × 0.116 eV (polaron), +0.68 eV (O2).
- Δμ_O(T, pO2): Reuter & Scheffler table (2001) + (kT/2) ln pO2; H2/H2O buffer from ΔG° = −176 kJ/mol.
- Defect equilibrium: ideal dilute mass action, charge balance n = x + 2[V_O] − 4[V_Ti]; one-temperature (all frozen at anneal T) and two-temperature (V_Ti frozen at anneal,
  V_O re-equilibrated to 900 K) variants.
- Sensitivity: polaron gain 0/0.101/0.116/0.135 eV per e, O2 correction 0/1.36 eV, mobility ×1/3–×3, ±0.5 eV on the reaction energy, x = 0.01–0.10 (sensitivity.py).

**Scripts:** comp_analysis.py, defect_model.py, vo_analysis.py, sensitivity.py, capacity.py, ambipolar.py, fingerprints.py, make_*.py; `./final_analysis.sh` regenerates everything.
