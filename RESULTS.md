
## Pseudopotentials
- Source: Quantum ESPRESSO pseudopotential library (pslibrary 1.0.0, PBE, PAW), https://pseudopotentials.quantum-espresso.org
- Not tracked in git (pseudo/*.UPF is gitignored). Download each file separately.
- Ta.pbe-spn-kjpaw_psl.1.0.0.UPF, MD5 70e26a4a8c1f0430003df9f0e8af0a92 (verified on both machines)

## 30-atom polaron values: NOT VALIDATED, not project results (decision by Dev, 2026-11-15)
Kept as a record only. Do not report these as trapping energies. Reasons:
1. The extra electron is delocalized over all nine metal sites (largest single-site d-occupation
   gain ~0.17 e; a small polaron would be ~1 e). See "Caveat found 2026-11-14" below.
2. The runs are not spin-polarized (no nspin = 2).
3. The 30-atom cell repeats every 3.83 A along a-b, so a localized electron would sit 3.83 A from
   its own images. See "Cell-size problem" below.
4. The 2x2x2 k-mesh is 0.80 eV off in total energy compared with 3x3x3. See "k-point convergence test" below.

### 30-atom values, not validated (total energies in Ry; E_frozen - E_relaxed, tot_charge = -1, 13.6057 eV/Ry)

| System | Neutral relax | Frozen electron | Relaxed electron | Polaron energy (eV) |
|---|---|---|---|---|
| Pristine | -3431.53114476 | -3430.84455676 | -3430.85150622 | 0.0946 |
| Ta9 | -3824.63158809 (10 BFGS steps) | -3823.94061440 (29 iter) | -3823.94748794 (20 BFGS steps) | 0.0935 |
| Ta5 | -3824.62518831 (8 BFGS steps) | -3823.93400701 (29 iter) | -3823.94064044 (12 BFGS steps) | 0.0903 |

- Neutral cell: Ta9 is 0.087 eV lower than Ta5 (stability result, not a trapping result).
- Ta5 frozen and relaxed runs: 241.00 electrons, convergence achieved, JOB DONE.
- A first attempt at the Ta5 relaxed run was killed mid-SCF (machine sleep, no QE error); its partial output is kept as relax_Ta5_electron.out.killed. The reported result is from the full rerun with identical input.
- Differences from pristine: Ta9 -1.0 meV, Ta5 -4.3 meV. No trapping conclusion has been drawn yet; whether these are outside numerical noise is still to be discussed.

## Caveat found 2026-11-14: extra electron is delocalized in all charged runs above

All charged runs above are non-spin-polarized (no nspin = 2). Comparing Hubbard d-occupations
(Tr[ns], final step) with the neutral runs, the extra electron spreads over all nine Ti/Nb/Ta sites:

| Run | Largest single-site gain | Site |
|---|---|---|
| Pristine relaxed electron | +0.165 | M5 (Nb) |
| Ta5 relaxed electron | +0.117 | Ti2 |

A small polaron would put roughly 0.8-1 electron on one site. So the 0.09 eV values above are the
lattice relaxation of a mostly delocalized electron, not small-polaron trapping energies, and the
pristine/Ta9/Ta5 differences (1-4 meV) do not yet answer the trapping question.

### Spin-polarized test 1: relax_pristine_e_spin.in (finished 2026-11-15)
nspin = 2, starting magnetization 0.5 on atom 5 (relabeled Nb5, same pseudopotential and U), started
from the relaxed pristine electron geometry. Same cutoff, k-points, smearing and U values.
- bfgs converged in 15 scf cycles and 14 bfgs steps, JOB DONE, 241 electrons.
- Final energy -3430.87545762 Ry (0.33 eV below the nspin = 1 relaxed electron, -3430.85150622 Ry).
- Not a single polaron: total magnetization 0.00, with opposite moments on two sites
  (Tr[ns] up-down: Nb5 +0.536, Ti2 -0.567). d-occupation gain on Nb5 +0.137 vs neutral.

### Spin-polarized test 2: relax_pristine_e_spin_m1.in (finished 2026-11-15)
Test 1 plus tot_magnetization = 1 (121 up, 120 down), started from test 1's final geometry. First
attempt killed 03:15 when the Claude Code session ended (partial output kept as .killed); relaunched
detached at 11:47.
- bfgs converged in 2 scf cycles and 1 bfgs steps, JOB DONE. Final energy -3430.87544497 Ry
  (0.17 meV above test 1, i.e. the same state).
- Total magnetization 1.00. Spin (Tr[ns] up-down) split between two sites 5.43 A apart:
  Ti2 +0.568, Nb5 +0.537. Electron is localized, but on two non-neighboring sites, not one.
- Likely cause: Gaussian smearing (degauss 0.01 Ry) allows a fractional split between two
  near-degenerate localized states.

### Spin-polarized test 3: relax_pristine_e_spin_fixed.in (failed 2026-11-15)
Test 2 with occupations = 'fixed' (smearing and degauss removed), started from test 2's final geometry.
- convergence NOT achieved after 100 iterations. SCF accuracy fell to ~1e-5 Ry by iteration 50, then
  oscillated there (conv_thr 1e-8). Consistent with the electron hopping between two near-degenerate
  localized states. No energy. Output kept.

### Spin-polarized test 3b: relax_pristine_e_spin_fixed2.in (stopped 2026-11-15)
Test 3 with SCF-convergence settings only: mixing_beta 0.3 -> 0.1, mixing_mode = 'local-TF',
electron_maxstep = 300. Physical settings unchanged.
- Same plateau: SCF accuracy flat at ~2e-5 Ry from iteration ~90 to 117. Stopped by hand at 17:33
  (would not reach 1e-8). Output kept.

## Cell-size problem (found 2026-11-15)
The 30-atom primitive cell has a lattice translation (a-b) of only 3.83 A. An electron placed on
one site is 3.83 A from its own periodic images, so the calculation describes a chain of electrons,
not one isolated polaron. Small-polaron calculations normally need >= ~10 A between images. This
likely explains all of the above (delocalized in nspin = 1, two-site split with smearing, no SCF
convergence with fixed occupations).
- Structure itself checked and fine: all 9 metals are 6-coordinated (M-O 1.75-2.40 A) once both
  periodic images of the apical O along the 3.83 A axis are counted.
- make_pristine_distorted.py was written but NOT run (it moves the apical O14 asymmetrically).

### Supercell timing benchmark: scf_pristine_neutral_sc.in (finished 2026-11-15)
90-atom supercell built by make_supercell_1x3.py from the relaxed neutral pristine geometry:
A1 = a, A2 = 3(b-a), A3 = c (10.42 x 11.50 x 12.07 A, volume 1229.16 A^3 = 3 x primitive).
Neutral SCF, all settings as relax_pristine_neutral.in except K_POINTS 2 1 2 (same k-density).
720 electrons, 4 k-points, ~6.7 GB RAM. Purpose: measure cost before deciding on the supercell.
- Converged in 23 iterations, JOB DONE, 2h16m wall (~6 min per SCF iteration).
- E = -10294.41624087 Ry. 3 x primitive neutral (-3431.53114476) = -10294.59343428 Ry, so the
  supercell is 2.41 eV higher. Structure checked: all 27 metals 6-coordinated, O bond count 162 = 27 x 6.
- Suspected cause: the 2x1x2 supercell mesh samples different k-points than the primitive 2x2x2 mesh.

### Unfolding check: scf_pristine_neutral_unfold.in (finished 2026-11-15)
Built by make_unfold_check.py: the 30-atom relaxed neutral cell with exactly the 12 k-points that
the supercell's 4 k-points unfold to.
- Converged in 25 iterations, JOB DONE. E = -3431.47207222 Ry.
- 3 x E = -10294.41621666 Ry vs supercell -10294.41624087 Ry: difference 0.33 meV. The supercell
  is built correctly; the 2.41 eV gap was entirely k-point sampling.
- Same 30-atom structure, different k-points: -3431.47207 (12 unfolded pts) vs -3431.53114 (2x2x2),
  0.80 eV apart. The 2x2x2 mesh is far from converged in total energy. Polaron energies are
  same-mesh differences so much of this should cancel, but it needs a convergence test.

## k-point convergence test (finished 2026-11-15)
scf_pristine_neutral_k3.in and _k4.in: relaxed neutral pristine 30-atom cell, SCF, K_POINTS 3 3 3
and 4 4 4. Everything else identical to the unfolding check. Run in sequence.

| Mesh | k-points | E (Ry) | Change from previous |
|---|---|---|---|
| 2x2x2 | 8 | -3431.53114476 | n/a |
| 3x3x3 | 14 | -3431.47210776 | +0.803 eV |
| 4x4x4 | 36 | -3431.46667798 | +73.9 meV (2.46 meV/atom) |
| 12 unfolded supercell points | 12 | -3431.47207222 | 0.5 meV from 3x3x3 |

Total energy is not yet converged at 4x4x4 (still moving 2.5 meV/atom). The supercell 2x1x2 mesh is
equivalent to about the 3x3x3 level, not better. Not yet tested: convergence of energy DIFFERENCES
(charged vs neutral, frozen vs relaxed), which is what the polaron energy uses.

## Localization gate: scf_pristine_e_sc_spin.in (finished 2026-11-16)
90-atom pristine supercell at the relaxed neutral geometry, tot_charge = -1, nspin = 2,
tot_magnetization = 1, starting_magnetization 0.1 on all Ti and Nb (no site favoured), 2x1x2 mesh.
- 721 electrons (361 up, 360 down). Converged in 40 iterations, JOB DONE, 6h52m wall.
- E = -10293.74265555 Ry. Total magnetization 1.00, absolute 2.14 Bohr mag/cell.
- NOT localized. Spin (Tr[ns] up-down) is spread evenly over the three periodic copies of two sites:
  Ti (30-atom index 2) +0.25 each, Nb (30-atom index 9) +0.17 each; every other site < 0.06.
  No site above 0.5. d-occupation change per site at most +0.06 vs the neutral supercell.
- Per Dev's instruction, stopped here: no Ta or other dopant runs.
- Note: this SCF is at the undistorted (frozen) geometry. A small polaron normally needs the lattice
  to distort around it, so a delocalized result here does not rule out a polaron after relaxation.

## Seeded polaron relaxation: relax_pristine_e_sc_seed9.in (running; restarted 2026-11-16 13:05)
First attempt (started 06:16) died silently at 11:14 during the first SCF (iteration 24, accuracy ~2e-6 Ry),
one minute after the Claude app released its power assertion; no QE error, disk and memory fine.
Partial output kept as relax_pristine_e_sc_seed9.out.killed. Relaunched with run_pw_launchd.sh (launchd
job, independent of the terminal and the Claude app), identical input.
Purpose: test whether a localized electron is stable once the lattice can relax. Built by
make_sc_polaron_seed.py from the 90-atom neutral supercell:
- supercell atom 9 (first copy of 30-atom site 9) relabeled Nb9, same pseudopotential and U
- its 6 O neighbours pushed outward by 0.1 A (initial guess only; BFGS relaxes everything)
- tot_charge = -1, nspin = 2, tot_magnetization = 1, starting_magnetization 0.5 on Nb9 only
- all other settings as scf_pristine_neutral_sc.in. 721 electrons, ~9.4 GB RAM.
Reading the result: if the electron stays on one site (> ~0.5 e) and the final energy is below the
delocalized gate energy (-10293.74265555 Ry), a small polaron is stable and
E_trap = E(gate, delocalized) - E(this, relaxed). If it spreads back out, no stable polaron at site 9.
Expected finish: Nov 19.

- Status 2026-11-17 14:19: still running (first BFGS step: 2 energies done). Battery about to run out; if the Mac dies the run must be restarted (rename the partial output to .killed first).

### Restart after battery shutdown (2026-11-17 16:15)
relax_pristine_e_sc_seed9.out stopped at 14:26 when the Mac lost power. It completed 3 SCF energies
(-10293.71600627, -10293.75316050, -10293.76707906 Ry; forces 0.315 then 0.162 Ry/Bohr), so the
lattice is relaxing and the energy is falling. Already 0.33 eV below the delocalized gate energy
(-10293.74265555 Ry); not a result until the relaxation converges.
Restarted as relax_pristine_e_sc_seed9_r2.in (built by make_restart_from_last.py): same input, positions
from the last ATOMIC_POSITIONS block printed in the old output, new prefix. BFGS history starts fresh.

### Status before second power-down (2026-11-18 12:10)
relax_pristine_e_sc_seed9_r2 progress (forces in Ry/Bohr):

| SCF | Energy (Ry) | Total force | vs gate (eV) |
|---|---|---|---|
| r2 #1 (= old #3 geometry) | -10293.76707905 | 0.0798 | -0.332 |
| r2 #2 | -10293.77144996 | 0.0484 | -0.392 |

Forces keep falling (0.315, 0.162, 0.080, 0.048 across all SCFs). Latest positions copied to
seed9_r2_last_positions.txt. If the run dies, restart with
`python3 make_restart_from_last.py relax_pristine_e_sc_seed9_r2 relax_pristine_e_sc_seed9_r3`
then `./run_pw_launchd.sh relax_pristine_e_sc_seed9_r3`. Not a result until BFGS converges and localization is checked.

### Second power loss and restart (2026-11-19)
Battery guard auto-saved at 4% (11:25, commit 17c80c9); Mac died ~11:46. r2 completed 5 SCFs:
energies -10293.76707905, -10293.77144996, -10293.77498381, -10293.77722711, -10293.77806572 Ry;
forces 0.0798, 0.0484, 0.0403, 0.0288, 0.0210 Ry/Bohr. Last energy is 0.482 eV below the
delocalized gate energy. At SCF #5 the spin is concentrated on atom 9 (site moment 0.35 vs next 0.08).
Restarted 12:58 as relax_pristine_e_sc_seed9_r3 (positions after r2 step 5, built by make_restart_from_last.py).

## Pristine 90-atom polaron result (2026-11-21)
Seeded relaxation stopped by Dev's decision at 09:51 after 14 SCF/BFGS steps (r1 3, r2 5, r3 6):
energy had stopped changing (last 4 steps -0.0034 eV total, last step -1.7 meV) while the max force
component crawled 0.0030 -> 0.0026 Ry/Bohr (QE default stop is 0.001). Output kept as
relax_pristine_e_sc_seed9_r3.out (+ .stopped_final copy); final evaluated geometry in
pristine_polaron_final_positions.txt.

| Quantity | Value |
|---|---|
| E(delocalized, neutral geometry) = gate | -10293.74265555 Ry |
| E(localized, relaxed), last SCF | -10293.77969580 Ry |
| **Trapping energy E_trap = E(deloc) - E(loc)** | **0.504 eV** |
| Max force component at stop | 0.0026 Ry/Bohr (total force 0.0099) |

Localization (last SCF, spin up minus down in the Hubbard d occupation):
atom 9 (Nb, site 9) **0.818**, next Ti2 0.141, Nb5 0.098. Site moment atom 9 0.365 vs next 0.078.
In the delocalized gate the largest single-site value was 0.248 (shared over 3 Ti2 copies and
3 Nb9 copies). So the extra electron forms a **small polaron on Nb site 9**.
E_trap uses the same definition as before (frozen = charged at neutral geometry, minus relaxed).
Caveats: stopped above the default force threshold; 2x1x2 mesh (~3x3x3 primitive level) not converged
in absolute energy, difference convergence untested; reference geometry is the 30-atom neutral relaxed
structure tiled, not re-relaxed in the supercell.

## Ta runs (started 2026-11-21 09:53, Dev: "Go with Ta, now")
Built by make_sc_ta.py, identical protocol to pristine, one Ta per 90 atoms:
- Ta9: Ta on supercell atom 9 (the pristine polaron site), seeded on atom 9.
- Ta5: Ta on supercell atom 5 (site-5 copy nearest atom 9, 3.89 A), seeded on atom 9 (Nb).
Each: delocalized reference SCF (scf_TaX_e_sc_spin, forces printed) then seeded relax
(relax_TaX_e_sc_seed9). Stop rule matching where pristine was stopped: forc_conv_thr 3.0d-3,
etot_conv_thr 3.0d-4. Running in sequence via run_chain_launchd.sh (log chain_ta.log).
Note for interpretation: U(Ta-5d)=3.1 eV vs U(Nb-4d)=5.2 eV (from the original setup), so a smaller
U on Ta by itself disfavours localization on Ta (open limitation).

## PROBLEM FOUND 2026-11-22: reference geometry not at equilibrium -> 0.504 eV is NOT final
scf_Ta9_e_sc_spin (charged delocalized reference, Ta on atom 9) converged in 75 iterations,
E = -10686.84056405 Ry, and printed forces: total 0.20 Ry/Bohr, largest single-atom forces 0.05 Ry/Bohr
on atoms 5-7 A from Ta, identical in all three supercell copies (e.g. atoms 8/68, 55/85). So the forces
come from the starting structure itself (30-atom neutral cell relaxed with the old 2x2x2 mesh, tiled 3x),
not from Ta. Confirmed in the pristine polaron relaxation: atoms 6-9 A from the polaron moved up to
0.12 A, more than the polaron site's own neighbours (mean 0.05 A).
Consequence: E(deloc at unrelaxed geometry) - E(loc relaxed) = 0.504 eV also contains the relaxation
energy of the starting structure. **Treat 0.504 eV as an upper bound, not the trapping energy.**
Fix (same definition, same parameters): relax the neutral supercell first, compute the delocalized
reference there, and seed the Ta polarons from their own relaxed neutral geometries.
pipeline_relaxed_ref.py runs the 8 steps in order (log pipeline.log), started 10:06 via
run_pipeline_launchd.sh. Ta chain stopped 15 min into relax_Ta9_e_sc_seed9 (partial output kept as
relax_Ta9_e_sc_seed9.out.killed). scf_Ta9_e_sc_spin.out kept but superseded.

### Step 1 done: neutral pristine supercell relaxed (2026-11-24 11:51)
relax_pristine_neutral_sc (+ _r2, _r3 resumed after two clean battery stops via prefix.EXIT /
restart_mode='restart'): bfgs converged, 15 SCF / 14 BFGS steps, QE default thresholds,
final max force component 0.00099 Ry/Bohr.
E = -10294.44101131 Ry vs -10294.41624087 Ry for the tiled starting geometry:
**relaxation energy of the starting structure = 0.337 eV** (per 90-atom cell). Mean atom shift 0.025 A,
max 0.187 A; the three copies relaxed identically (asymmetry 0.0000 A), as they should with no defect.
This confirms most of the old 0.504 eV was structural relaxation, not polaron trapping. The corrected
E_trap comes from step 2 (scf_pristine_e_sc_spin_rlx, started 11:51, 721 electrons) and the existing
localized energy -10293.77969580 Ry.

### Speed-up (2026-11-24, Dev asked to shorten the timeline)
Ta seeded relaxations (relax_Ta9_e_sc_seed9_rlx, relax_Ta5_e_sc_seed9_rlx) now start from the converged
pristine polaron geometry (pristine_polaron_final_positions.txt) with Ta swapped in, instead of the
0.1 A push from the neutral geometry. Same settings, same stop rule (forc 3e-3, etot 3e-4); only the
starting guess changes, so fewer BFGS steps are needed (pristine needed 14 from the push). The
electron is free to leave site 9 if Ta does not bind it. Inputs pre-built so the running pipeline uses them.

## CORRECTED pristine trapping energy (2026-11-25 02:00)
Step 2 scf_pristine_e_sc_spin_rlx (+ _r2 after a clean battery stop): converged (42 iterations in r2),
721 electrons, charged delocalized reference at the relaxed neutral geometry.
E = -10293.76977476 Ry (0.369 eV below the old gate at the unrelaxed geometry).
Electron delocalized as expected: largest spin d-occupations 0.226 (3 Ti2 copies) and 0.173 (3 Nb9 copies).

| Quantity | Value |
|---|---|
| E(delocalized, relaxed neutral geometry) | -10293.76977476 Ry |
| E(localized polaron on Nb9, relaxed) | -10293.77969580 Ry |
| **Pristine E_trap (corrected)** | **0.135 eV** |

Caveats: the localized run was stopped at max force 0.0026 Ry/Bohr with the energy still drifting
~2 meV/step, so E_trap may be slightly underestimated (order 0.01 eV). Same k-mesh caveat as before.
The old 0.504 eV is superseded. The Ta runs use this same reference protocol.

## Step 3 done: Ta9 neutral supercell relaxed (2026-11-26 19:35)
relax_Ta9_neutral_sc (+ _r2, _r3, _r4 after three clean low-battery stops, each resumed with
restart_mode='restart'): bfgs converged in 8 scf cycles / 7 bfgs steps, JOB DONE, 720 electrons,
largest force component 0.00098 Ry/Bohr (atom 22), total force 0.0037.
Final energy -10687.54183792 Ry. Relaxation from the pristine relaxed geometry with Ta swapped onto
atom 9: 0.0013 Ry = 0.017 eV (Ta barely distorts the lattice, as expected for a Nb-sized ion).
Step 4 scf_Ta9_e_sc_spin_rlx (charged delocalized reference, 721 electrons) started 19:35.

### Step 4 restart with mixing_beta 0.1 (2026-11-27 11:04, approved by Dev)
scf_Ta9_e_sc_spin_rlx stalled: scf accuracy flat at ~2.5e-6 Ry for ~16 iterations (37-53) while the total
energy was already stable to ~1e-5 Ry (abs. magnetization 2.06, like the pristine reference's 2.17 =
delocalized). To avoid waiting up to ~18 h for the 100-iteration limit, it was stopped cleanly and resumed
as scf_Ta9_e_sc_spin_rlx_r2 (restart_mode='restart', density/wavefunctions read from file) with
mixing_beta 0.3 -> 0.1. Convergence aid only; conv_thr 1e-8 and all physical settings unchanged.

## Step 4 done (accepted): Ta9 charged delocalized reference (2026-11-27 19:00)
scf_Ta9_e_sc_spin_rlx_r2 (beta 0.1) stalled again at estimated accuracy ~1e-6 Ry (~35 iterations flat in
total). Dev approved stopping it and using the settled energy (marker file scf_Ta9_e_sc_spin_rlx_r2.accepted;
pipeline ok() honours it). E = -10686.86886721 Ry, stable to ~5e-6 Ry (<0.1 meV) over the last ~35
iterations, i.e. >1000x below the size of E_trap. 721 electrons, total magnetization 1.00, abs 2.06.
Same rule will be used for Ta5 if its charged reference stalls the same way.

Spin distribution (Tr[ns] up-down): electron is spread, not localized, but it AVOIDS the Ta-containing copy:
Ti62 0.361, Ti32 0.343, Ti2 0.139, Nb69 0.138, Nb39 0.134, ... Ta9 0.046. In pristine the three copies were
equal (Ti 0.226 x3, Nb9-type 0.173 x3). So Ta pushes the extra electron away from its own region; the
near-degenerate choice between copies probably explains the SCF sloshing/stall. First hint that Ta at site 9
does not attract the electron; the seeded relaxation will show whether a polaron still forms there.

Step 5 relax_Ta9_e_sc_seed9_rlx started 19:00 from the pristine polaron geometry with Ta on atom 9
(verified identical coordinates), 721 electrons.

### Step 5 SCF stall -> conv_thr 1e-6 (2026-11-28 15:28, approved by Dev)
relax_Ta9_e_sc_seed9_rlx_r2 (resumed after a battery stop) stalled in its first SCF at estimated accuracy
~5e-7 to 2e-6 Ry for ~30 iterations (same behaviour as the Ta9 charged reference). Energy at the starting
(pristine-polaron) geometry: ~-10686.84037 Ry, i.e. ~0.39 eV ABOVE the Ta9 delocalized reference, and the
spin did not concentrate on Ta9 (Tr[ns] up-down: Ti2 0.26, Ta9 0.25, Nb39 0.20, Nb69 0.20; pristine polaron
had Nb9 0.82). Restarted as relax_Ta9_e_sc_seed9_rlx_r3 with conv_thr 1e-8 -> 1e-6 and upscale = 1 (so QE
does not tighten it back to 1e-8 near convergence). Energy error ~1e-6 Ry (~1e-5 eV), negligible vs E_trap;
forces/stop rule (forc 3e-3, etot 3e-4) unchanged. Same change will be used for the Ta5 seeded relax if needed.

### Observation during step 5 (2026-11-29 06:45) - open interpretation question
After the first BFGS move (initial total force 0.23 Ry/Bohr), the second SCF of relax_Ta9_e_sc_seed9_rlx
(r3/r4) is sloshing: estimated accuracy 2e-4..9e-4 Ry for ~35 iterations, energy jumping by ~5e-3 Ry between
iterations, near -10686.864 Ry (within ~0.07 eV of the Ta9 delocalized reference). The spin has moved OFF the
Ta copy onto the equivalent Nb sites of the two pristine copies and nearby Ti: Nb39 0.26, Nb69 0.24,
Ti2 0.22, Ti32 0.21, Ti62 0.20 (Ta9 not in the top 5). Interpretation question: Ta on site 9 does not hold the
polaron, but the electron may simply trap on an ordinary Nb9-type site away from the Ta (pristine-like
polaron). In this 90-atom cell (1 Ta per 3 formula-unit copies) the 'other copies' are only ~1 cell away,
so this run tests "is the Ta site itself a trap", not "does Ta remove trapping in the material".

### Step 5 re-seeded: relax_Ta9_e_sc_seed39_rlx (2026-11-29 13:21, approved by Dev)
relax_Ta9_e_sc_seed9_rlx (electron and spin seed on Ta9) stopped after 50+ sloshing SCF iterations in its 2nd
ionic step (no settled second energy); marked relax_Ta9_e_sc_seed9_rlx_r4.superseded, all files kept.
Suspected reason (NOT tested): spin split between the Nb9-type sites of the two Ta-free copies (Nb39, Nb69).
The seed9 attempt never converged, so it is inconclusive about trapping on Ta; U(Ta) 3.1 vs U(Nb) 5.2 also
disfavours Ta. Report both seed attempts: seed39 was chosen after seed9 failed.
New seed breaks the tie: pristine polaron geometry translated by one copy (-1/3 along b, atom i -> i+30
cyclically, verified exact), so the polaron distortion sits on Nb39; Ta stays on atom 9 (in an undistorted
copy); starting magnetization 0.5 on atom 39 (separate species label NbS, same Nb pseudopotential and
U 5.2 eV) instead of on Ta. Settings as the approved Ta9 seeded relax (conv_thr 1e-6, upscale 1, forc 3e-3,
etot 3e-4). E_trap reference unchanged (scf_Ta9_e_sc_spin_rlx_r2). This answers: does the electron still
form a polaron on a normal Nb next to the Ta, and how strongly bound is it?
Ta5 keeps the original plan (seed on Nb9, same copy as Ta5).

## Audit (2026-11-29, requested by Dev; no calculation or setting changed)
Matches between pristine and Ta inputs: cutoffs, smearing, k-mesh, cell, Ti/Nb U, charge and magnetization.
Issues:
1. Ta9 delocalized reference: never met conv_thr 1e-8 and has an uneven spread (Ti62 .36, Ti32 .34, Ti2 .14) unlike
   pristine (.23 x3). Uniqueness untested; a lower state would reduce Ta9 E_trap.
2. Unequal convergence: conv_thr 1e-8 (pristine polaron) vs 1e-6 (Ta seeds); pristine stopped by hand.
3. Delocalized pristine total energy includes -TS = -0.00051 Ry (0.007 eV); localized is 0. This lowers E_trap by
   ~7 meV. Ta reference -TS was never printed (run was stopped before SCF convergence).
4. U(Ta) 3.1 vs U(Nb) 5.2; U sensitivity untested. No charged-cell correction (same for both, may partly cancel).
5. Only one pristine polaron site (Nb9) was tested; another site could be lower.
6. Site question: find_m1.py (farthest Nb from Ti) gave 0-indexed site 6; classify_sites.py (shared oxygens) gives
   index 7 as the only corner-sharing M1. Ta5/Ta9 (indices 4, 8) are edge-sharing. README M1 text is unverified.
7. E_trap is not conductivity: it has no hopping barrier and no carrier concentration. Ta5+ replacing Nb5+ adds no carriers.
8. Seed choice was made after seeing seed9 fail; Ta9 early value 0.131 eV was seen before any decision rule was set.
Early Ta9 (seed39, unrelaxed): E_trap 0.1307 eV vs pristine 0.1350. Not a final value.

## Donor screen plan (2026-11-29, written before any result; Dev delegated the choice)
screen_donors.py: rule, limits and U values are in its header. Native arm64 QE 7.6 must match the pristine k3 energy
(QE 7.5 under Intel emulation) to 1e-5 Ry first. Ta9 (seed39) is paused cleanly and resumes afterwards; it is still reported.
- Native check PASSED (2026-11-29 23:25): bench_native_pristine_k3 (arm64 QE 7.6, 4 MPI x 1 thread) = -3431.47210776 Ry, identical to
  QE 7.5 osx-64 (3 MPI x 2 threads). Wall 22m30s/24 iterations vs 28m43s/23 (about 1.3x per iteration; different process layout).

### Donor screen results (rule fixed beforehand, see above; all five reported as they finish)
- 2026-11-30 `screen_Nb_Ti` (extra Nb on Ti atom 1): converged in 33 iterations (estimated accuracy 8.8e-7 Ry), E = -3581.84324896 Ry,
  total magnetization 1.00, absolute 1.39. d-moments: dopant 0.778, Nb6 0.338, the other seven metals <= 0.034 each.
  **Dopant share 0.661 -> FAIL (deep) by the rule.** Same limits as stated in the plan (fixed atoms, 1 in 3 Ti, 30-atom cell);
  one starting state only, so a lower-energy state was not ruled out.
- 2026-11-30 `screen_Ta_Ti` (241 e): converged in 25 iterations (8.8e-7 Ry), E = -3974.91273717 Ry, total magnetization 1.00, absolute 1.87,
  -TS = -0.00140 Ry. d-moments: Ta 0.125; Nb6 0.411, Nb7 0.320, Nb5 0.240, Ti2 0.150, Nb9 0.120. **Dopant share 0.085 -> PASS (shallow) by the rule.**
  Caveat: U(Ta) 3.1 vs U(Nb) 5.2 (audit item 4) could affect this share; sensitivity to U(Ta) untested. Absolute > total magnetization not explained.
  ecutrho 240 is below this pseudopotential's suggested 264.
- 2026-11-30 `screen_Mo_Ti` (242 e): converged in 21 iterations (5.3e-7 Ry), E = -3611.38461849 Ry, total magnetization 2.00, absolute 2.37.
  d-moments: Mo 1.670, Nb6 0.203, Ti3 0.133. **Dopant share 0.797 -> FAIL (deep) by the rule.** ecutrho 240 < suggested 306.
- 2026-11-30 `screen_W_Ti` (ecutrho 240): DIVERGED, stopped at iteration ~16 (accuracy 1e3-8e3 Ry, |m| up to 400). Files kept as `*.diverged`.
  W pseudopotential suggests ecutrho 475; low cutoff is the suspected cause (not proven). Both W runs redone with ecutrho 480 only
  (`screen_W_Ti_rho480`, `screen_W_Ti_U31_rho480`). The shares are compared with the 240 runs; energies must not be.
- 2026-11-30 `screen_W_Ti_rho480` (U 6.2, 242 e): converged, 26 iterations (2.4e-7 Ry), E = -4007.59611752 Ry, total mag 2.00, absolute 2.56.
  d-moments: W 1.603, Nb6 0.267, Ti3 0.200. **Dopant share 0.726 -> FAIL.**
- 2026-11-30 `screen_W_Ti_U31_rho480` (U 3.1): converged, 29 iterations (3.6e-7 Ry), E = -4007.80301349 Ry, total 2.00, absolute 2.76.
  d-moments: W 1.262, Ti3 0.479, Nb6 0.314, Nb8 0.144. **Dopant share 0.544 -> FAIL.** Changing only U(W) 6.2 -> 3.1 moved the share 0.73 -> 0.54,
  so U matters a lot. W releases more to the host at lower U, but stays over the 0.5 line. Rule kept; no post-hoc change of metric.
- Ranking by share: Ta 0.085, W(U3.1) 0.544, extra Nb 0.661, W(U6.2) 0.726, Mo 0.797. Only Ta passes.

### Ta robustness checks (plan written 2026-11-30 before any of them ran; same rule, same limits)
The Ta pass may come from U(Ta) 3.1 < U(Nb) 5.2. Three 30-atom runs, each changing one thing vs screen_Ta_Ti:
1. `Ta_Ti_U52`: U(Ta) 5.2 (equal to Nb). 2. `Ta_Ti_rho480`: ecutrho 480. 3. `Ta_Ti_seedTa`: starting magnetization on Ta 1.0 instead of 0.1
   (other starting state; if it reaches a lower energy than screen_Ta_Ti by > 1e-3 Ry, its share replaces the first one).
Reading: all shares < 0.25 -> Ta pass is robust, go on to the 90-atom cell. U52 >= 0.25 -> Ta pass depends on U and is UNCLEAR, not a pass.
Reported whichever way it goes.
- 2026-11-30 `screen_Ta_Ti_U52` (U(Ta) 5.2, 241 e): converged, 24 iterations (8.3e-7 Ry), E = -3974.75787231 Ry, total mag 1.00, absolute 1.91,
  -TS = -0.00091 Ry. d-moments: Ta 0.118; Nb6 0.397, Nb7 0.332, Nb5 0.262, Ti2 0.147, Nb9 0.134. **Dopant share 0.080 -> PASS** (0.085 at U 3.1):
  the pass does not depend on U(Ta) in 3.1-5.2. Checks 2 and 3 still to come.
- 2026-11-30 `screen_Ta_Ti_rho480` (ecutrho 480, U 3.1, 241 e): converged, 23 iterations (7.0e-7 Ry), E = -3974.91041180 Ry, total mag 1.00,
  absolute 1.87, -TS = -0.00140 Ry. d-moments: Ta 0.125; Nb6 0.410, Nb7 0.319, Nb5 0.239. **Dopant share 0.086 -> PASS** (0.085 at 240).
- 2026-11-30 `screen_Ta_Ti_seedTa` (start moment on Ta 1.0): converged, 23 iterations (7.8e-7 Ry), E = -3974.91273608 Ry (1.1e-6 Ry from screen_Ta_Ti,
  i.e. same state), total mag 1.00, absolute 1.88. Ta 0.125. **Dopant share 0.085 -> PASS.**
  All three Ta checks pass (0.080, 0.086, 0.085): robust by the plan. Go to the 90-atom cell. Screen limits still apply.

## 90-atom Ta on Ti (plan written 2026-11-30 before any result; choice delegated by Dev)
Question: in the bigger cell, does the electron donated by Ta(Ti) self-trap, and how strongly compared with pristine (0.135 eV)?
Cell: 1 Ta on Ti atom 1 of 90 (1 of 9 Ti). Runner ta_ti_sc.py (native QE 7.6, np 3 x OMP 2 to keep memory at the level of the earlier runs).
All settings as the pristine runs (U Ta 3.1). Steps:
 A `relax_TaTi_ion_sc`: donor ionized, tot_charge +1, 720 e, nspin 1, relaxed from the relaxed pristine geometry (conv_thr 1e-8).
 B `scf_TaTi_e_sc`: at A geometry, neutral 721 e, nspin 2, tot_magnetization 1, no seed (counterpart of the pristine delocalized reference).
 C seeded polaron relax, neutral 721 e: pristine polaron distortion on Nb9 (same copy as Ta) and, if time, on Nb39 (a copy without Ta);
   conv_thr 1e-6, upscale 1, forc 3e-3, etot 3e-4 as Ta9. E_trap = E(B) - E(C), lowest C found.
Checks first: B must be genuinely spread (no site above about the pristine reference's 0.25 moment); if B localizes itself, E_trap is undefined and that is reported.
Reading, fixed now: pristine is tot_charge -1 and this is neutral, so a charged-cell background mismatch exists (not corrected). Difference from 0.135 eV
 smaller than 0.03 eV -> no clear change. Lower by >0.03 eV -> weaker trapping; higher by >0.03 eV -> stronger trapping.
Even weaker trapping is not a conductivity result: carriers come from Ta, hopping barrier not computed. Ta9 seed39 stays paused until after this
(order changed from the earlier plan because Ta9 adds no carriers); it is still to be finished and reported.
- Step C input builder written (2026-11-30): ta_ti_c.py, dry run on A's current geometry passed (Nb9 5.09 A and Nb39 7.44 A from Ta, settings
  identical to the Ta9 seed39 run except neutral). Seed displacement = pristine polaron minus relaxed pristine, added to A's final geometry.
  Nothing from C has run. Builds only after A converges; runs only after B is checked.
- 2026-12-01 **A `relax_TaTi_ion_sc` done** (tot_charge +1, nspin 1, conv_thr 1e-8): bfgs converged in 12 scf cycles / 11 bfgs steps, 13:32.
  E = -10838.59298489 Ry. Last SCF 12 iterations (9.6e-11 Ry). Final: total force 0.0041, largest component 8.8e-4 Ry/Bohr (atom 3, limit 1e-3),
  energy error 3.4e-5 Ry (limit 1e-4). 90 atoms, Ta on atom 1. Largest moves from relaxed pristine: Nb6 0.078 A, Ti3 0.058, Nb7 0.039, Ta 0.038.
  Electrons: A 720, B 721 (361 up, 360 down). B's geometry equals A's final geometry (difference 0). QE prints IEEE floating-point notes at exit; JOB DONE.
  Run was on and off battery; no restart was needed.
- 2026-12-01 13:32 B `scf_TaTi_e_sc` started automatically (neutral, nspin 2, tot_magnetization 1, starting_magnetization 0.1, conv_thr 1e-8, beta 0.3). At iteration 17 the accuracy
  is 3e-4 Ry, total magnetization 1.00, absolute 2.4 and falling. Not converged; no localization conclusion yet.
- 2026-12-01 19:14 **B `scf_TaTi_e_sc` accepted as stalled-but-settled** (same handling as the Ta9 reference, scf_Ta9_e_sc_spin_rlx_r2.accepted, 2026-11-27).
  Estimated accuracy stuck at 4e-6 to 1e-5 Ry for iterations 27-50 (~3 h). Total energy over iterations 30-49: -10837.91281 to -10837.91287 Ry
  (spread 6e-5 Ry = 0.8 meV; E_trap reading limit is 30 meV). Default electron_maxstep 100 would have taken ~7 h more and most likely failed.
  Decision (mine, under Dev's delegation): marker scf_TaTi_e_sc.accepted, clean stop via TaTi_e_sc.EXIT. E(B) for E_trap = mean of iterations 30-49,
  with +-3e-5 Ry (0.4 meV) uncertainty; stopped cleanly at iteration 49 (19:14, 'Program stopped by user request', JOB DONE).
  **E(B) = -10837.91282668 Ry** (mean of iterations 30-49; min -10837.91286533, max -10837.91280576, sd 1.7e-5 Ry).
  **Localization check (pre-set rule: spread = no site above about the pristine reference's 0.25):** Tr[ns] up-down, iterations 39-49:
  Ti62 0.25-0.28 (wobbles), Ti32 0.195, Ti2 0.194, Nb69 0.173, Nb9 0.15-0.16, Nb39 0.15-0.16, Ta 0.008; total magnetization 1.00, absolute 2.15.
  Same pattern as the pristine reference (Ti2-type 0.25 x3, Nb9-type 0.17 x3; absolute 2.14), slightly uneven between copies: Ti62 (a Ta-free copy) carries a bit more.
  The pristine localized polaron had Nb9 0.82. **Reading: spread (pass), with the Ti62
  value at the edge of "about 0.25" noted.** The wobble of Ti62 is the likely reason the SCF stalls. Ta keeps essentially none of the electron.
- 2026-12-01 19:15 **C seed9 `relax_TaTi_e_sc_seed9` started** (ta_ti_c_run.py via run_tatic_launchd.sh, launchd isef.tatic; same battery/restart
  handling as A/B). Inputs for seed9 and seed39 built by ta_ti_c.py (seed 5.10 A / 7.45 A from Ta, shortest bond 1.73 A). seed39 runs only after seed9 is checked.
  Early reading: E(B) - E(first SCF of C) is a lower bound on E_trap for this site (relaxation can only lower E(C)).
- 2026-12-01 22:38 **C seed9 first SCF converged** (24 iterations, 4e-7 Ry; 721 e; total mag 1.00, absolute 1.64). E(C, start geometry) = -10837.92122603 Ry.
  Spin (Tr[ns] up-down): **Nb9 0.816** (localized; pristine polaron Nb9 0.82), Ti2 0.143, Nb5 0.099, Nb39 0.081, Nb69 0.077, Ta < 0.03. -TS = 0.
  **Early reading: E(B) - E(C start) = 0.00840 Ry = 0.114 eV = lower bound on E_trap at this site** (relaxation can only lower E(C)).
  Against the pre-set reading (pristine 0.135 eV, +-0.03 eV band): the final value cannot be "weaker trapping by > 0.03 eV" (would need < 0.105).
  It will be "no clear change" (0.105-0.165) or "stronger" (> 0.165), depending on how much relaxation adds. Caveats unchanged: pristine was
  tot_charge -1, this is neutral (background mismatch not corrected); B energy is a stalled-SCF mean (+-0.4 meV). Relaxation continues.
- 2026-12-02 04:58 **C seed9 done**: bfgs converged in 2 scf cycles / 1 bfgs step (stop rule forc 3e-3, etot 3e-4, as Ta9). Final E = -10837.92142716 Ry.
  Last step: energy error 2.0e-4 Ry, gradient error 3.0e-3 Ry/Bohr (at the limit), total force 0.0115, SCF correction 0.0016 (conv_thr 1e-6, so forces carry some noise).
  721 e. Spin: **Nb9 0.812** (localized), Ti2 0.146, Nb5 0.102, Nb39 0.081, Nb69 0.078.
  **E_trap(Ta on Ti, Nb9 site, 5.1 A from Ta) = E(B) - E(C) = 0.00860 Ry = 0.117 eV** (pristine 0.135 eV).
  **Pre-set reading: difference -0.018 eV, inside +-0.03 -> no clear change in trapping at this site.**
  Caveats: (1) pristine polaron used QE default thresholds (forc 1e-3, etot 1e-4, conv_thr 1e-8); this run stopped at the looser Ta9 rule after 1 step,
  so further relaxation could raise E_trap by a few meV (step 1 added 2.7 meV). (2) Pristine tot_charge -1 vs neutral here (background mismatch, not corrected).
  (3) E(B) is a stalled-SCF mean (+-0.4 meV). None of these is near 0.03 eV except possibly (2), whose size is unknown.
- 2026-12-02 05:13 **C seed39 `relax_TaTi_e_sc_seed39` started** (same settings; polaron on Nb39, 7.45 A from Ta, a Ta-free copy). Purpose: is the electron
  bound to the dopant? Reading fixed now: E(seed39) - E(seed9) = binding of the polaron to Ta. Lower than ~0.03 eV (about kT at room temperature is 0.026 eV)
  -> electron not held by Ta: Ta acts as a donor whose electrons behave like the pristine polaron. Higher -> electron tied to the dopant (reported as such).

### 2026-12-02 07:50 — seed39 progress; hopping-barrier step prepared
- seed39 (electron seeded on Nb39, 7.45 A from Ta): first SCF at iteration 18, 721 e, spin 0.84 on Nb39
  (localized as intended). Unconverged energy ~ -10837.92098 Ry, about +6 meV vs seed9 final (not final).
- Missing piece for conductivity is mobility, so next step after seed39 is a polaron hop-barrier estimate:
  hop Nb9 -> Nb39 (3.83 A, nearest equivalent site). Linear interpolation between the two relaxed polaron
  geometries, one SCF at the midpoint; E(mid) - E(end) = upper bound on the adiabatic barrier.
  Pristine: scf_hop_pristine_mid.in (built, hop_mid.py; ends = pristine polaron and its 1-cell translation,
  E(end) = -10293.77969580 Ry). Ta on Ti: scf_hop_TaTi_mid.in, built from seed9/seed39 finals when done.
  Reading rule (set now): Ta barrier lower than pristine by > 0.03 eV = mobility gain; within ±0.03 = no change.
  Same cutoffs/U/smearing as endpoints; conv_thr 1e-6 (endpoints 1e-8 pristine / 1e-6 Ta).

### 2026-12-02 09:13 — seed39 first SCF converged (early binding result)
- relax_TaTi_e_sc_seed39 first SCF converged in 23 iterations: E = -10837.92104161 Ry, 721 e, spin 0.82 on Nb39
  (electron localized 7.45 A from Ta, as intended).
- Binding (pre-set rule: < 0.03 eV = not bound to Ta):
  E(seed39 first SCF) - E(seed9 final) = +5.2 meV; same-stage comparison vs seed9 first SCF (-10837.92122603) = +2.5 meV.
  Both far below 0.03 eV -> the trapped electron is NOT held by Ta; it sits on Nb sites near or far from Ta equally.
- E_trap at this site (first SCF, before relax) = 0.112 eV (pristine 0.135, seed9 0.117). Relaxation continues (force stage).

### 2026-12-02 13:13 — seed39 bfgs step 2 SCF
- After the first force stage (gradient 5.0e-3 > 3e-3, so not converged), SCF 2: E = -10837.92125328 Ry, spin 0.81 on Nb39.
  Binding vs seed9 final = +2.4 meV (< 0.03 eV: not bound, unchanged conclusion). E_trap here = 0.1146 eV.

### 2026-12-02 13:14 — seed39 stopped by decision; hop-barrier runs started
- seed39 stopped during its bfgs step-2 force stage (marker relax_TaTi_e_sc_seed39.accepted). Reason: the question it
  answers (is the electron bound to Ta?) is settled at +2.4 meV, and another relax step would move that by tenths of meV;
  each step costs ~3.5 h. Endpoint used: E = -10837.92125328 Ry at the last printed geometry (after bfgs step 1).
  Final seed39 numbers: binding +2.4 meV (not bound); E_trap 0.115 eV (pristine 0.135, seed9 0.117).
- Started hop_run.py (launchd isef.hop): scf_hop_pristine_mid (721 e confirmed) then scf_hop_TaTi_mid.
  Ta midpoint = halfway between seed9 final and seed39 endpoint; max atom shift from either end 0.059 A, min distance 1.73 A.
  Pristine barrier = E(mid) - (-10293.77969580). Ta barrier = E(mid) - mean of its two ends (ends differ by 2.4 meV; reported both ways).

### 2026-12-02 15:43 — pristine hop run resumed
- Stopped cleanly at 14:19 (battery 17%), resumed on AC as scf_hop_pristine_mid_r2 from SCF iteration 9 (restart worked).
  Runner AC gate lowered 20% -> 12% (battery showed 'AC attached; not charging' at 16%; battery guard still stops at 10%).

### 2026-12-02 18:02 — pristine hop barrier (midpoint) done
- scf_hop_pristine_mid_r2 converged (25 iterations), 721 e, spin shared Nb9 0.47 / Nb39 0.47 (symmetric transition state as expected).
  E(mid) = -10293.77145485 Ry; E(end) = -10293.77969580 Ry -> pristine hop barrier (linear-path upper bound) = 0.112 eV.
- scf_hop_TaTi_mid started 18:02 (721 e).

### 2026-12-02 20:00 — Analysis and plan if the Ta barrier shows no change
Order-of-magnitude conductivity from our own numbers (sigma = n e mu, small-polaron hopping):
- n: composition Ti(1-x)Ta(x)Nb2O7 gives one electron per Ta whichever cation site Ta ends on (Ta5+ replaces Ti4+ in the
  formula; TNO has Ti/Nb site mixing anyway). Binding 2.4 meV means essentially all are free at room temperature.
  Our cell, 1 Ta per 90 atoms (x = 1/9): n = 1/1229 A^3 = 8.1e20 cm^-3.
- mu = (a^2 nu / 6kT) exp(-Ea/kT), a = 3.83 A (Nb9->Nb39), nu = 1e13 Hz (assumed typical optical-phonon frequency),
  Ea = 0.112 eV (pristine, upper bound) -> mu ~ 1e-3 cm^2/Vs. sigma ~ 0.1-0.2 S/cm.
- Pristine TNO measured < 1e-9 S/cm (literature; d0 insulator). So the estimate is ~8 orders higher; even 99.9 %
  compensation or a 10x prefactor error leaves a large gain. Scales linearly with x (x = 0.01 -> ~0.01 S/cm).
Caveats: compensation by cation vacancies under oxidizing synthesis (not computed; argue reducing/inert synthesis);
during lithiation Li adds far more electrons than Ta, so the gain matters most in the delithiated/early state;
nu and the 1/6 factor are assumptions; barrier is a linear-path upper bound (same method for pristine and Ta).
Literature consistency: pentavalent substitution for Ti is claimed to raise TNO conductivity (Toshiba patents);
Nb-rich Ti(1-x)Nb(2+x)O7 (same donor mechanism) reported improved performance.
Next calculations (one at a time, priority order): (1) finish Ta midpoint; (2) hop next to Ta (electron on a Nb
neighbour of Ta) to rule out a local speed bump; (3) quarter-point image on the pristine path to check barrier shape.

### 2026-12-02 21:23 — Ta-on-Ti hop barrier (midpoint) done
- scf_hop_TaTi_mid converged (27 iterations), 721 e, spin shared Nb9 0.43 / Nb39 0.43 (transition state as expected).
  E(mid) = -10837.91355864 Ry. Barrier vs seed9 end 0.107 eV, vs seed39 end 0.105 eV, vs mean 0.106 eV.
- Pristine 0.112 eV -> difference -0.006 eV: inside the pre-set ±0.03 eV band = NO CHANGE in hopping (upper bounds, same method).
- Conclusion so far: Ta on Ti adds one free electron per Ta (binding 2.4 meV) whose trapping (0.115-0.117 vs 0.135 eV) and
  hopping (0.106 vs 0.112 eV) are the same as pristine within our resolution. Conductivity gain comes from carrier number.
- Open risk: all polaron sites tested are 5.1-7.5 A from Ta. The nearest Nb to Ta (Nb5, Nb65 at 3.3 A) could bind the
  electron. Next: polaron relax on Nb5 (3.3 A from Ta) vs its copy Nb35 (far), same protocol, binding = E(Nb5) - E(Nb35).
- 21:25 started nn_run.py (launchd isef.nn): scf_TaTi_e_sc_nn5 then scf_TaTi_e_sc_nn35. Same start for both (step-A geometry,
  six O pushed 0.10 A, spin seeded on the site). Screen rule: if both localize and |E(nn5) - E(nn35)| < 0.03 eV -> not bound
  next to Ta either; if nn5 is lower by > 0.03 eV -> relax both (ta_ti_nn.py inputs ready) to get the real binding.

### 2026-12-03 01:40 — NN screen step 1 done: scf_TaTi_e_sc_nn5 (electron seeded on Nb5, 3.30 Å from Ta)
- Converged in 36 SCF iterations, JOB DONE, 721 electrons, total magnetization 1.00.
- E = -10837.89945510 Ry.
- Spin on atom sphere: Nb5 0.42, next largest 0.015 → electron localized on Nb5 as seeded.
  (For scale: first SCF of the seed9/seed39 relaxes gave 0.36 on the seeded site.)
- Geometry: neutral Ta-on-Ti relaxed + 0.10 Å outward O push around the site (not relaxed), same as nn35 will use.
- No conclusion yet: binding = E(nn35) - E(nn5) needs scf_TaTi_e_sc_nn35 (started 01:40).

### 2026-12-03 05:04 — NN screen step 2 done: scf_TaTi_e_sc_nn35 (electron seeded on Nb35, 6.34 Å from Ta) → RESULT
- Converged in 26 SCF iterations, JOB DONE, 721 electrons, total magnetization 1.00.
- E = -10837.90004106 Ry.
- Spin: Nb35 0.42, next largest 0.015 → localized as seeded.
  This is the same localization as nn5 (0.42), so the comparison is like for like (same geometry recipe).
- E(nn5) - E(nn35) = +0.00058596 Ry = +0.008 eV.
  The site next to Ta is 8 meV HIGHER, not lower.
- Rule set in advance: |ΔE| < 0.03 eV → not bound.
  Result: the extra electron is NOT bound next to Ta either.
- Combined with seed9 vs seed39 (binding +2.4 meV at 5.1 vs 7.5 Å): no trapping by Ta at any tested distance (3.3–7.5 Å).
- Conclusion for Ta on Ti, all computed:
  - (1) donates one electron per Ta;
  - (2) the dopant does not hold it;
  - (3) the polaron trap depth is unchanged (0.115–0.117 vs 0.135 eV);
  - (4) the hop barrier is unchanged (0.106 vs 0.112 eV).
  So the electron carrier density rises with Ta content while mobility per carrier is unchanged.
  Electronic conductivity σ = n e μ rises in proportion to n.
- No relaxation of nn5/nn35 needed (pre-set rule: only if nn5 were lower by > 0.03 eV).

### 2026-12-03 — Experimental check of the mechanism (literature) and the compensation question
- Our computed mechanism: Ta5+ on a Ti4+ site gives one extra electron. That electron forms a mobile Nb4+/Ti3+ polaron, is not trapped by Ta, and hops with an unchanged barrier.
- Experimental test of the same mechanism (extra electrons in TiNb2O7, introduced by removing O instead of by Ta):
  - Voskanyan, Jayanthi & Navrotsky, Chem. Mater. 2022, "Vacancy Control in TiNb2O7" (osti.gov/biblio/1909090).
  - H2 reduction at 900 °C raised the electronic conductivity by almost 10 orders of magnitude.
  - So the extra electrons in TiNb2O7 do conduct; adding carriers is what raises σ.
  - This matches our computed picture: polaron hopping barrier ~0.11 eV, so the carriers are mobile at room temperature.
- Patents US10056615 / US10361429 claim the same donor mechanism for pentavalent substitution on Ti (Ta among the listed elements), with no measured Ta data.
- Compensation (cation vacancies eating the donated electrons) was not computed.
  - It matters mainly for oxidizing synthesis. The experiment above shows that under reducing (H2) or inert synthesis the electrons survive.
  - Practical recommendation: Ta-substituted TNO made under Ar/H2.
  - A full charged-defect formation-energy calculation would take several days and needs chemical-potential and band-edge choices. It is listed as optional further work.

### 2026-12-03 — Compensation check set up (comp.py, launchd isef.comp; waits for AC before starting)
- Question: do Ti vacancies form and eat the electrons that Ta donates?
- Neutral-cell reaction, so no charged-defect corrections and no dielectric constant are needed:
  D + O2 → C + TiO2(rutile)
  - D = 90-atom cell with Ta on Ti sites 3, 33, 61, 63; 4 donated electrons, nspin=1 (delocalized).
  - C = same + Ti vacancy at site 2 (89 atoms); donors fully compensated, no free electrons.
  - ΔE(Δμ_O) = E(C) + E(TiO2) − E(D) − E(O2) − 2Δμ_O.
    ΔE < 0 → compensation favoured; ΔE > 0 → the electrons survive.
- Corrections to apply when reading the result:
  - polaron localization lowers D by about 4 × 0.12 eV;
  - PBE O2 overbinding (literature fit about 1.36 eV per O2) shifts the O2 reference.
  I will report ΔE against Δμ_O, with air at synthesis temperature (Δμ_O ≈ −1.3 eV at ~1100 °C) and Ar/H2 (≈ −2.5 to −3 eV) marked.
- Caveat: 4 of 9 Ti replaced is far heavier doping than intended. The result gives the sign and a rough crossover, not a precise number.
- Steps, one at a time:
  - relax_rutile (vc-relax, 6 atoms, minutes);
  - relax_O2 (box, about 1 h);
  - relax_comp_C (about 1 day);
  - relax_comp_D (about 1 day).
- Note: P.ok() treats vc-relax as an SCF; I will check bfgs convergence by hand.

### 2026-12-03 05:27 — Compensation check, reference step 1 done: TiO2 rutile
- relax_rutile (vc-relax): bfgs converged in 5 steps; Final enthalpy −534.1887994 Ry (P = 0).
  - Cell: a = 4.643 Å, c = 3.026 Å, V = 65.24 Å³ (exp. 62.4 Å³; +4.5%, normal for PBE+U).
  - pw.x segfaulted at the start of the automatic final SCF.
  - Geometry accepted (relax_rutile.accepted); the energy was redone as an SCF at the final cell.
- scf_rutile: converged, JOB DONE, 48 electrons. E = −534.18940196 Ry for 2 TiO2.
  - E(TiO2) = −267.09470098 Ry per formula unit.
  - Agrees with the relax enthalpy to 0.6 mRy.
- Next: relax_O2 (running, on battery at 100%), then the two 90-atom relaxes (wait for AC).

### 2026-12-03 05:28 — Compensation check, reference step 2 done: O2 molecule
- relax_O2: 22-bohr cubic box, triplet (total magnetization 2.00), bfgs converged, JOB DONE.
- O–O bond 1.229 Å (exp. 1.207; PBE typical 1.22–1.23).
- E(O2) = −83.03921015 Ry.
- Both references are done. relax_comp_C and relax_comp_D wait for AC (runner polls every 2 min).

### 2026-12-03 16:10 — relax_comp_C progress and PRELIMINARY compensation estimate (comp_analysis.py)
- relax_comp_C_r2 (89 atoms, 712 e) bfgs steps so far: E = -12284.24642 (step 1, total force 0.957), -12284.62086 (0.437),
  -12284.68933 (0.152), -12284.70404 Ry (step 4 SCF). Relaxing normally; not converged yet.
- comp_analysis.py (no pw.x) evaluates dE(dmu_O) = E(C) + E(TiO2) - E(D) - E(O2) - 2 dmu_O. Until relax_comp_D exists it
  ESTIMATES E(D) = E(P) + 4[E(B) - E(P)] (P = relaxed pristine, B = 1 Ta on Ti neutral delocalized); this ignores Ta-Ta
  interaction and band filling. C's energy can only go down, so dE can only go down. Labelled PRELIMINARY.
- dmu_O for synthesis conditions: Reuter & Scheffler (2001) table + kT/2 ln pO2; H2 buffer from H2O/H2 = 1e-3 at 900 C.
- Result now (eV): dE(0) = -5.87 raw, -5.40 with polaron correction (+4 x 0.116), -6.76 with polaron + O2 correction (-1.36).
  Crossover dmu_O (electrons survive only below it): -2.93 raw, -2.70 +pol, -3.38 +pol+O2.
  | condition | dmu_O | dE (+pol) | dE (+pol+O2) |
  | air 900 C | -1.40 | -2.61 | -3.97 |
  | air 1100 C | -1.66 | -2.09 | -3.45 |
  | Ar, pO2 1e-5 atm, 900 C | -1.90 | -1.61 | -2.97 |
  | 5% H2/Ar, H2O/H2 1e-3, 900 C | -3.84 | +2.27 | +0.91 |
- **Reading (preliminary): if Ta-doped TNO is made in air or plain Ar, Ti vacancies form and remove Ta's electrons
  (no conductivity gain). The electrons survive only if it is made or annealed in H2-containing gas.** This is the same
  behaviour known for Nb-doped TiO2 (conductive only when grown reducing). Not a surprise physically, but it changes the
  recommendation from "Ar/H2 is advisable" to "a reducing H2 step is required". Final numbers wait for relax_comp_D.
- Consequence: under H2, O vacancies also form and donate electrons by themselves. To see what Ta adds beyond plain reduction,
  queued vo.py (launchd isef.vo): waits for COMP D COMPLETE, then 3 unrelaxed SCF screens with one 2-fold O removed
  (O12 Nb-Nb, O16 Ti-Nb, O26 Ti-Ti; nspin 1, conv_thr 1e-6), then relaxes the lowest. E_f(V_O) = E(VO) + E(O2)/2 + dmu_O - E(P).
  Same cutoffs/U/k/smearing/pseudopotentials. Starts only when no pw.x is running.

### 2026-12-03 16:17 — Mobility prefactor from our own data, and checks against measurements (no pw.x)
- **Attempt frequency no longer assumed.** Two-parabola (Marcus) picture of the hop Nb9 -> Nb39 using our pristine polaron geometry and its
  1-cell translation: mass-weighted displacement between the two ends sum m_i dr_i^2 = 1.267 amu A^2 (largest atom move 0.115 A);
  reorganization energy lambda = 4 x E_a = 4 x 0.112 = 0.448 eV (non-adiabatic Marcus E_a = lambda/4; our E_a is a linear-path upper bound).
  omega = sqrt(2 lambda / dQ^2) -> **nu = 13 THz = 1.3e13 Hz** (earlier assumed 1e13: confirmed).
- Mobility mu = (a^2 nu / 6 kT) exp(-E_a/kT), a = 3.83 A, E_a = 0.112 eV (pristine; Ta 0.106), 298 K: **mu = 1.6e-3 cm^2/Vs**.
- Carrier density for Ti(1-x)Ta(x)Nb2O7, one electron per Ta, volume 136.6 A^3 per formula unit (our relaxed cell / 9):
  n = x * 7.32e21 cm^-3. sigma = n e mu: x = 0.01 -> 0.019 S/cm; x = 0.05 -> 0.094; x = 0.11 (our cell) -> 0.21; x = 0.25 -> 0.47 S/cm.
  This holds only if the electrons are NOT compensated (see the compensation check: requires H2-containing synthesis/anneal).
- **Check 1: measured conductivity of electron-doped TNO at the same carrier density** (Griffith et al., J. Am. Chem. Soc. 141, 16706 (2019),
  doi 10.1021/jacs.9b06669, Table 1): Li0.25TiNb2O7 (0.25 extra electrons per formula unit, made by electrochemical lithiation)
  rho = 5e1 Ohm cm on a cold-pressed pellet -> sigma = 0.02 S/cm; the authors note such pellets read 1-2 orders more resistive than sintered
  pellets / single crystals -> intrinsic 0.2-2 S/cm. **Our prediction for 0.25 electrons per f.u. is 0.47 S/cm: inside that range.**
  Pristine TNO: rho ~ 1e9 Ohm cm (sigma 1e-9 S/cm). So "~8 orders of magnitude from one free electron per few formula units" is consistent
  with experiment when the electrons are present.
- **Check 2: polaron energy vs an independent DFT+U study**: Griffith et al. (U_Ti 5.2 eV, PBE+U, 1 extra electron in TNO) found the localized
  polaron 0.101 eV below the delocalized state. Our pristine trap depth 0.135 eV (90-atom cell, U_Ti = U_Nb = 5.2): same size.
- Check 3 (air-made doped TNO): W-doped TNO by solid-state synthesis reported 1.1e-5 S/cm vs 1e-9 pure (Cui et al., Rare Metals 42, 3364 (2023),
  composition W0.06Ti0.91Nb2O7, i.e. Ti vacancies built into the formula; full text paywalled, number from the abstract/search snippet).
  Uncompensated W at that level would give ~0.1 S/cm by our numbers; 1e-5 means nearly all donor electrons are lost, as our preliminary
  compensation estimate predicts for air synthesis. Other report: vacuum-annealed (O-deficient) TNO ~1e-3 S/cm vs 1e-11 as-made
  (Inada et al., Int. J. Appl. Ceram. Technol. 2019).

### 2026-12-03 16:25 — Compensation at a realistic Ta level (dilute mass action; PRELIMINARY like the energies it uses)
- Added to comp_analysis.py. Per formula unit: Ta x = 0.05, free polarons n, Ti vacancies v, x = n + 4v.
  Ideal-solution equilibrium of 4 e + Ti_Ti + O2 -> V_Ti + TiO2: v / (n/2)^4 = exp(-dE/kT) (2 Nb polaron sites, 1 Ti site per f.u.),
  frozen in at the synthesis temperature. Because 4 electrons go per vacancy, n scales as exp(dE/4kT): compensation is partial, not all-or-nothing.
- Surviving fraction of Ta electrons / conductivity (mu 1.6e-3 cm^2/Vs), range = with polaron correction ... with polaron + O2 correction:
  | condition | surviving | sigma (S/cm) |
  | air 900 C | 2e-2 ... 7e-4 | 2e-3 ... 7e-5 |
  | air 1100 C | 0.16 ... 9e-3 | 1.5e-2 ... 9e-4 |
  | Ar pO2 1e-5, 900 C | 0.24 ... 9e-3 | 2e-2 ... 8e-4 |
  | 5% H2/Ar, 900 C | 1.0 | 0.094 |
- Air values are upper bounds (slow cooling in air lets more vacancies form at lower T). Measured air-made W-doped TNO 1.1e-5 S/cm (Cui 2023)
  sits just below the air range: consistent. Reading unchanged: an H2-containing final anneal gives the full ~0.1 S/cm at 5% Ta.

### 2026-12-03 19:50 — relax_comp_C step 5; stop rule for both compensation relaxes (set before D starts)
- relax_comp_C_r2: step 5 E = -12284.71198032 Ry, total force 0.069 (steps: 0.957, 0.437, 0.152, 0.093, 0.069). Energy drops per step now
  0.0147 then 0.0079 Ry; each step ~2 h. Reaching QE's default thresholds could take 6-10 more steps.
- Stop rule (mine, under Dev's delegation; same for C and D): accept the geometry once a BFGS step lowers the energy by < 1e-3 Ry (0.014 eV).
  The reaction energy is read to about ±0.5 eV (polaron and O2 corrections), so what is left of the relaxation is negligible.
  accept_watch.sh (launchd isef.acceptwatch, every 5 min) writes NAME.accepted and prefix.EXIT; the last completed SCF energy is used.
  If C's remaining relaxation matters at all, it makes dE more negative (compensation slightly more favoured), not less.

### 2026-12-03 20:00 — Experimental report on Ta-doped TNO found
- Dong, Liu, Jiang, Liang et al., "A stable fast-charging TiNb2O7 anode material enabled by strong Ta-O bonds", Rare Metals (2025),
  doi 10.1007/s12598-025-03559-6 (found via Crossref; full text paywalled, abstract only).
- Abstract: a proper amount of Ta doping "improves the electrical conductivity, being successfully proved by experimental analyses";
  best sample Ta0.1-TNO; 85% capacity retention after 1500 cycles at 10C.
- Meaning for us: the direction of our prediction (Ta raises TNO's electronic conductivity) is confirmed by experiment. Their numbers,
  substitution site and synthesis atmosphere are not available to us, so the size of the gain cannot be compared yet. If they made it
  in air, our compensation estimate says only a small part of the possible gain was realized, and an H2 anneal should give much more:
  that is a testable prediction of this project.
- Earlier statement "no measured Ta-doped TNO data was found" (2026-12-03 literature check) is superseded.

### 2026-12-03 20:15 — Mass-action estimate vs Ta level (C at step 5 energy; D still estimated: PRELIMINARY)
- Surviving fraction of Ta electrons (polaron corr. ... polaron + O2 corr.), x = 0.01 / 0.05 / 0.10:
  air 900 C: 5e-2...2e-3 / 2e-2...6e-4 / 1e-2...3e-4. Ar 900 C: 0.5...2e-2 / 0.2...7e-3 / 0.1...4e-3. 5% H2/Ar 900 C: 1.0 at all three.
- The conclusion does not depend on the doping level: in air or Ar most electrons are lost; with an H2 anneal all survive.
- relax_comp_C_r2 on bfgs step 6 (20:11), running normally.

### 2026-12-04 08:25 — Full text of Voskanyan et al. (Chem. Mater. 2022, doi 10.1021/acs.chemmater.2c01569; OSTI accepted manuscript)
- Synthesis: TNO made in air at 1300 C (15 h), then reduced in 5% H2/Ar at 900 C for 0-50 h, quenched in H2/Ar.
- Room-temperature conductivity (pressed pellets): 7.4e-8 S/cm as made -> **13.3 S/cm after 1 h** (TiNb2O6.99 by their table; weight loss
  0.15 wt% would be about 0.035 O per formula unit, i.e. 0.02-0.07 extra electrons per f.u.) -> 18.2 S/cm for fully reduced TiNb2O6.
  Longer reduction precipitates rutile TiNb2O6 (from 4 h). Reduced samples stayed dark in air for months (metastable).
  Thermal reduction in Ar at 1400 C gives TiNb2O6.84 (delta 0.16), refilled by CO2.
- Comparison with our model (mu 1.6e-3 cm^2/Vs): 0.02-0.07 e per f.u. -> 0.04-0.13 S/cm, i.e. ~100x BELOW this measurement, while for
  Li0.25TiNb2O7 (Griffith) the model is inside the measured range. The two experiments differ by ~1000x per electron (13 S/cm at ~0.05 e
  vs 0.02 S/cm pellet at 0.25 e). Possible reasons: reduction concentrated near grain surfaces (percolating, more reduced shell; their
  1 h sample is not uniform), Wadsley/shear defects, pellet quality. **Reading: our sigma estimate is conservative; measured electron-doped
  TNO spans 0.02-13 S/cm for 0.02-0.25 extra electrons per f.u., and our numbers sit inside/below that span.**
- **Important for the project's claim:** 1 h in 5% H2 at 900 C makes undoped TNO conductive by itself. Our compensation estimate says Ta's
  electrons need about the same H2 step to survive. So "Ta alone" does not beat "H2 anneal alone" on conductivity; the honest framing is
  Ta + reducing anneal, where Ta adds carriers set by composition (do not depend on how far reduction went, do not need the lattice to lose
  O or form TiNb2O6). What Ta adds on top is exactly what the queued O-vacancy runs (vo.py) will quantify: at a given dmu_O, how many
  electrons come from O vacancies vs from Ta. If V_O formation is costly at mild reducing conditions where Ta electrons already survive
  (window), Ta gives conductivity under milder treatment than plain reduction needs.

### 2026-12-04 08:27 — Framing decision: compare Ta-doped vs pristine under the SAME synthesis condition
- The goal is "improves conductivity over pristine". The fair comparison is same treatment, different composition:
  - made in air: pristine ~1e-9 S/cm (measured). Ta-doped (x = 0.05-0.1): most electrons compensated but 0.03-2% survive (preliminary
    mass action) -> ~1e-5 to 2e-3 S/cm, i.e. 4-6 orders above pristine. Consistent with air-made W-doped TNO 1.1e-5 S/cm (Cui 2023) and with
    Dong 2025 (Ta-doped TNO, improved conductivity).
  - with an H2 anneal: both conduct; Ta adds x electrons per f.u. on top of those from O vacancies. Size of the gain = x vs 2*delta(V_O)
    at the same condition -> needs the O-vacancy runs (queued).
- So the claim "Ta improves conductivity over pristine" holds for both treatments (by orders of magnitude in air; by the ratio of carriers
  under H2), and the design rule "a reducing anneal unlocks most of Ta's electrons" is a result, not a weakness.

### 2026-12-04 08:31 — Combined defect model built (defect_model.py); preliminary inputs fail a sanity check -> numbers NOT used
- Model: Ta x, polarons n, Ti vacancies v (4 e each), O vacancies w (2 e each); n = x + 2w - 4v; ideal dilute mass action at the anneal T.
  Purpose: Ta-doped vs pristine free electrons under the same treatment, once E(D) and E_VO are computed.
- Until vo.py runs, E_VO was calibrated to Voskanyan's TGA (Ar, 1400 C, 1 h -> TiNb2O6.84): 3.6 eV (+pol) / 4.0 eV (+pol+O2) at dmu_O = 0.
- Problems found, so these preliminary outputs are not used for any conclusion:
  1. With everything frozen at the anneal temperature, the model gives pristine made in air ~1e-3 S/cm; measured is 1e-9. So oxygen
     must re-equilibrate on cooling (O diffuses fast, cations do not). Two-temperature version added (V_Ti frozen at anneal T, V_O refilled).
  2. Sanity check: the Schottky-type trio Ti_Ti + 2 O_O -> V_Ti + 2 V_O + TiO2 costs dE_Ti(0) + 2 E_VO = -5.5 + 2 x 3.6 = ~1.7 eV
     (+pol), i.e. far too cheap (would give V_Ti ~0.2 per f.u. in pristine). Either the estimated E(D) makes dE_Ti too negative, or the
     TGA calibration measures reduction by extended (Wadsley/shear) defects that are cheaper than an isolated point V_O (Voskanyan
     themselves describe point + Wadsley defects + shear planes), or both.
- Action: wait for computed E(D) (relax_comp_D) and computed E_VO (vo.py). Then rerun defect_model.py, and require the Schottky trio
  energy to be clearly positive (several eV) before trusting any concentration. The script is ready for that.

## 2026-12-04 10:30 — Defect model: two-temperature (cooling) step added (PRELIMINARY inputs, not used for conclusions)
- `defect_model.solve2`: Ti vacancies frozen at the anneal T (900 C); O vacancies re-equilibrate with the same gas down to 900 K, then frozen.
- Effect (calibrated E_VO, preliminary dE_Ti): pristine made in air drops from ~3e-5 S/cm (one-temperature) to ~6e-8 S/cm, much closer to the measured insulator (~1e-9).
  So refilling of O vacancies on cooling explains most of the earlier sanity-check failure.
- **Flag (surprising, reported to Dev):** with these inputs, Ta-doped made in air ends at about the same value as pristine. The Ti vacancies frozen at 900 C
  (formed when O-vacancy electrons were present at high T) eat the Ta electrons once the O vacancies refill. This contradicts the "Ta-only" mass-action estimate
  (1e-5 to 2e-3 S/cm in air, section 3.5/3.6 of the report). With 5% H2 the Ta benefit remains (0.18 -> 0.27 S/cm at x = 0 -> 0.10 here).
- Not a conclusion yet: dE_Ti still uses the ESTIMATED E(D) and an UNRELAXED-C energy, and E_VO is calibrated, not computed. Both are what relax_comp_C/D and vo.py deliver.
  Decision: once computed, report BOTH models (one-T and two-T) as the bounds for the air case; the H2 result is the robust headline.

## 2026-12-04 11:45 — relax_comp_C accepted; chain paused for low battery
- relax_comp_C_r2 accepted by the pre-set stop rule at 10:55 (last step dE = -0.94 mRy < 1 mRy; force 0.026 Ry/bohr).
  **E(C) = -12284.73493355 Ry** (12 BFGS energies in r2). Nothing deleted; the .out ends during the final (unneeded) force step.
- comp_analysis with this E(C) and the still-ESTIMATED E(D): dE(0) raw -6.29 eV; crossover dmu_O -2.9 to -3.6 eV.
  Air/Ar: Ti vacancies favoured; 5% H2/Ar 900 C: electrons survive. Same picture as before.
- Battery at 7% on battery power: I stopped the comp.py controller (this also ended the final C force step) so relax_comp_D would not start and die mid-run.
  New launchd job isef.resume (resume_after_power.sh, in ~/Library/LaunchAgents, survives a reboot) restarts the chain on AC >= 15%: C skipped (accepted), D starts; vo.py waiter restarted if missing.

## 2026-12-04 11:55 — Decision: which model to trust for the air case
- The two-temperature model (preliminary inputs) predicts almost no donor benefit in air-made TNO. Experiment says otherwise:
  air-made W-doped TNO 1.1e-5 S/cm vs 1e-9 S/cm pure in the same report (Cui 2023), and Ta-doped TNO reported more conductive (Dong 2025).
  A donor made in air therefore does raise conductivity by about 4 orders in practice. The two-T model with these inputs is too pessimistic
  (likely causes: estimated E(D), calibrated E_VO, ideal-dilute statistics, and V_Ti frozen at full 900 C equilibrium, which overstates V_Ti because cation
  vacancies need long anneals to equilibrate).
- Decision for the final write-up: the air case is anchored on experiment plus the Ti-vacancy-only estimate (1e-5 to 2e-3 S/cm, matching Cui's 1.1e-5);
  the two-T model is reported as a pessimistic bound. The headline claim (Ta's electron is a free, mobile polaron; a reducing anneal unlocks the full effect)
  does not depend on this choice. Final numbers after relax_comp_D and vo.py.
- Status: chain paused at 6% battery (no pw.x); isef.resume restarts relax_comp_D on AC.

## 2026-12-04 13:10 — relax_comp_D started (charger connected)
- Dev plugged in; chain restarted by hand (flag .resume_comp -> .resume_comp.done), comp.py waited for 12% then started relax_comp_D at 13:08.
- Checked: 724 electrons (4 Ta on Ti, +4 vs pristine), 90 atoms, ortho-atomic U (Ti/Nb 5.2, Ta 3.1), 4 k-points, smearing 0.01 Ry. Same settings as C.
- Same 1 mRy acceptance rule as C (accept_watch.sh covers relax_comp_D). vo.py waiter alive, starts after "COMP D COMPLETE".

## 2026-12-04 16:15 — relax_comp_D first SCF done
- First (unrelaxed) SCF: E = -12468.29626250 Ry, 37 SCF iterations, no errors. 0.44 eV ABOVE the 4x(1-Ta) estimate (Ta-Ta interaction / band filling in the 4-Ta cell).
- Relaxation can only lower E(D), which raises dE. So dE0 with this unrelaxed E(D), -6.73 eV raw, is a strict lower bound; the estimate gave -6.29 eV.
  Either way air/Ar favour Ti vacancies and 5% H2 does not (crossover moves by at most ~0.2 eV). Waiting for the relaxed value.
- Force step running (about 70-80 min per step, as for C). Laptop back on AC.

## 2026-12-04 18:15 — relax_comp_D BFGS step 2 (interim, still relaxing)
- E(D) step 2 = -12468.37697327 Ry: already 0.66 eV BELOW the 4x(1-Ta) estimate and 1.10 eV below the unrelaxed SCF (large Ta-induced relaxation, force was 0.46).
- Since E(D) can only go lower, dE0 >= -5.63 eV raw (crossover dmu_O <= -2.6 (+pol) / -3.3 (+pol+O2) eV). These are bounds that keep moving in Ta's favour.
- Dilute mass action at x = 0.05 with this bound: air 900 C 0.1-4 % of Ta electrons survive (sigma 1e-4 - 4e-3 S/cm); air 1100 C / Ar 900 C 2-40 %;
  5% H2 all survive (0.09 S/cm). Pristine air-made ~1e-9 S/cm. So the air case is already 5-6 orders above pristine and not yet final.

## 2026-12-04 22:15 — relax_comp_D stopped cleanly at low battery (step 3), waiting for charge
- Step 3: E(D) = -12468.39207876 Ry, force 0.068 (from 0.46 -> 0.19 -> 0.068). Another -0.21 eV vs step 2 -> dE0 >= -5.43 eV raw.
- 21:13 battery_guard requested the clean stop (comp_D.EXIT); pw.x finished the step and wrote restart files, JOB DONE 21:51. Snapshot + last positions saved and pushed by the guard.
- Charger reported "AC attached; not charging" at 1% (45 W adapter); charging resumed by 22:14. comp.py resumes as relax_comp_D_r2 (restart_mode) at >= 12%.

## 2026-12-05 09:26 — relax_comp_D ACCEPTED; FINAL compensation result (both cells computed)
- relax_comp_D_r2 accepted by the same stop rule as C at 08:21 (last step dE -0.98 mRy, force 0.026). **E(D) = -12468.40128592 Ry**, 724 electrons.
  The final force step is still running and then exits; vo.py starts automatically after "COMP D COMPLETE".
- **Reaction D + O2 -> C + TiO2 at dmu_O = 0: dE = -5.29 eV raw, -4.83 eV +polaron, -6.19 eV +polaron +O2 corr.**
  The relaxed 4-Ta cell is 1.43 eV lower than the 4x(1-Ta) estimate, so compensation is weaker than the preliminary numbers said.
- Crossover (Ta electrons survive below): dmu_O = -2.4 (+pol) to -3.1 (+pol+O2) eV.
- Surviving Ta electrons, x = 0.05 (Ti-vacancy-only mass action, frozen at anneal T), sigma with mu = 1.6e-3:
  | condition | survive | sigma (S/cm) | pristine same condition |
  |---|---|---|---|
  | air 900 C | 0.3-8 % | 3e-4 - 8e-3 | ~1e-9 |
  | air 1100 C | 3-47 % | 3e-3 - 4e-2 | ~1e-9 |
  | Ar (1e-5 atm) 900 C | 4-74 % | 3e-3 - 7e-2 | (insulating; V_O run pending) |
  | 5% H2 900 C | 100 % | 0.09 | 13 S/cm measured (O vacancies) |
- **Sensitivity (sensitivity.py; polaron gain 0/0.101/0.116/0.135 eV per e, O2 corr 0/1.36, mobility x1/3-x3, extra dE +-0.5 eV, x = 0.01-0.10):**
  air 900 C worst case 6e-6 S/cm (x = 0.01) to 1e-5 (x = 0.10), median ~1e-3; every combination is >= 6000x pristine made the same way.
- Combined defect model with the final dE_Ti: Schottky check dE_Ti(0)+2E_VO(cal) = +2.3 to 2.5 eV (+pol), +0.9 to 1.1 eV (+pol+O2).
  Two-temperature model: +pol: air pristine 2e-5, Ta 5% 7.5e-3 S/cm (x400); +pol+O2: both ~1e-6 (no gain). The air gain in the two-T variant still depends on the O2 correction
  and on the CALIBRATED E_VO; the computed E_VO (vo.py, next) decides it. The earlier flag (2026-12-04 10:30) is thus resolved in Ta's favour for 3 of 4 model variants.
- H2-annealed: Ta electrons all survive, but O vacancies give pristine ~1-13 S/cm by themselves; Ta adds ~0.1 S/cm (5 %). So the Ta advantage is largest in air/inert
  synthesis, small after a strong H2 reduction. Practical design window: inert-gas or mildly reducing anneal, where pristine stays insulating and most Ta electrons survive.

## 2026-12-05 09:43 — O-vacancy screen started (vo.py)
- COMP D COMPLETE 09:36; scf_vo12 started 09:40. Checked: 89 atoms, 714 electrons (720 pristine - 6 for one O), ortho-atomic U, 4 k-points, smearing 0.01 Ry, nspin 1.
- Site labels verified from the relaxed pristine geometry: O12 Nb(1.82)/Nb(2.06 Å), O16 Nb(1.79)/Ti(2.07), O26 Ti(1.75)/Ti(1.92). Then scf_vo16, scf_vo26, relax of the lowest.
- accept_watch.sh extended to relax_vo* (same 1 mRy stop rule), before the O-vacancy relax starts.

## 2026-12-05 09:44 — Design map figure (figures/fig_design_map.png, make_design_map.py)
- Predicted sigma of Ta-doped TNO vs anneal pO2 at 900 C, x = 0.01/0.05/0.10, with the full sensitivity band for x = 0.05.
- Reading: the whole band lies >= 3.5 orders above air-made pristine at every pO2; Ta electrons are fully kept below pO2 ~1e-12 atm (median) and mostly kept in Ar.
  Pristine under reducing conditions (O-vacancy electrons) is added once vo.py gives E_VO.

## 2026-12-05 10:14 — vo_analysis.py ready (computed E_VO -> Ta vs pristine, one-T and two-T, Schottky check). Tested only with a FAKE energy (code path check, no result).

## 2026-12-05 11:16 — First O-vacancy energy (scf_vo12, UNRELAXED, Nb-Nb bridging O): PRELIMINARY
- scf_vo12 E = -10252.48197809 Ry -> E_VO(dmu_O = 0) = 5.98 eV raw (5.75 +pol, 6.43 +pol+O2). Unrelaxed = upper bound; vo16, vo26 and the relax follow.
- Schottky check now passes: dE_Ti + 2 E_VO = +6.7 eV (was +1 to 2.5 with the calibrated E_VO).
- **Two-temperature model reproduces air-made pristine: 3e-10 - 6e-9 S/cm (measured ~1e-9).** Ta 5 % air-made 3e-4 - 8e-3 S/cm -> x1e6.
- Ta gain over pristine, air/Ar, all four model variants (one-T/two-T x +pol/+pol+O2): x500 to x2e6. **The air/inert-case conclusion no longer depends on the model choice.**
- H2 case not yet reliable: predicted pristine 1e-4 - 7e-3 S/cm vs 13 S/cm measured, i.e. this unrelaxed E_VO is too high for strong reduction
  (relaxation, polaron localisation, vacancy clustering / Magneli-type shear at large delta). Wait for the relaxed value before quoting an H2 Ta gain.

## 2026-12-05 11:25 — Capacity cost of Ta and the optimum Ta content (capacity.py)
- Theoretical capacity (5 Li per f.u. pristine = 387.7 mAh/g). Each Ta removes one Ti4+/3+ couple and pre-fills one d state (Ta5+/4+ inactive in 1-3 V):
  x = 0.01: -0.8 %, 0.02: -1.6 %, 0.05: -3.9 %, 0.10: -7.6 % (if Ta5+/4+ is active: -0.6/-1.2/-2.9/-5.6 %).
- Conductivity in air-made material (sensitivity.py medians, 900 C): x = 0.01 6e-4, 0.05 1e-3, 0.10 1e-3 S/cm. Compensation saturates the gain:
  10x more Ta gives < 2x more conductivity but 10x the capacity cost.
- **Design conclusion: x ~ 0.01-0.02 Ta is the optimum for air/inert synthesis (>1e5x pristine conductivity for < 2 % capacity).**
  Higher Ta only pays off with a reducing anneal (where all Ta electrons survive and sigma scales with x).

## 2026-12-05 11:27 — Does Ta remove the electronic bottleneck? (ambipolar.py, order of magnitude)
- Li uptake into a particle needs Li+ and e- together: sigma_amb = sigma_e sigma_i/(sigma_e + sigma_i).
  sigma_i from Nernst-Einstein with room-T D_Li = 1e-13 - 1e-11 cm2/s (GITT on TNO/C and single crystals ~1.4e-13; nano/rGO composites ~1e-11)
  and 0.1-0.5 Li per f.u. -> sigma_i ~ 5e-10 - 2e-7 S/cm.
- Pristine (sigma_e 1e-9) is electron-limited or co-limited; with Ta, even the WORST-case air-made value (6e-6 S/cm at 1 % Ta) makes sigma_e >> sigma_i,
  so transport becomes purely ion-limited. Estimated speed-up of the ambipolar (chemical) diffusion at the insulating start of lithiation: x1.5 - x230.
- Readings: (1) 1 % Ta already removes the electronic limit -> agrees with the capacity optimum (x ~ 0.01-0.02). (2) Beyond that, rate is set by Li+ motion,
  so the honest claim is "Ta removes the electronic bottleneck", not "Ta makes charging 1e6x faster". (3) Lithiation self-dopes TNO (7 orders, Griffith 2019):
  Ta acts as a permanent "pre-lithiation" level of electrons that is present even in the fully delithiated (charged-anode-empty) state.
- Caveat: GITT D values already include some electronic limitation; a factor-of-few gain is in line with reported rate improvements of donor-doped TNO.

## 2026-12-05 11:28 — Can Ta be put into TNO? Solubility evidence + the key recipe detail
- US 9,806,338 B2 (UT-Battelle/ORNL): TiNb1.8Ta0.2O7 (Ta for 10 % of Nb, sol-gel, 700 C) is single-phase, XRD "assigned to TiNb2O7 with no impurity phase";
  245 mAh/g at 1C, 88 % retention after 1000 cycles at 5C. Ti2Nb10-xTaxO29 (0 < x < 2) also made. Nominal TiNb(2-y)Ta(y)O7 for y up to 1.9 claimed.
- Shannon radii (CN 6): Ta5+ 0.64 Å = Nb5+ 0.64 Å, Ti4+ 0.605 Å. Ta fits the TNO cation sites; Ti/Nb are already disordered over the same sites in TNO.
- **Key distinction:** the patent's Ta-for-Nb is ISOVALENT (5+ for 5+) -> no extra electrons, and it performs "similar to TNO" (consistent with our picture).
  Our donor is Ta-for-TI (5+ for 4+): the electrons come from the cation STOICHIOMETRY Ti(1-x)Ta(x)Nb2O7, not from a particular crystallographic site.
  Recipe: replace TiO2 by Ta2O5 in the precursor mix (Ti:Ta:Nb = 1-x : x : 2), not Nb2O5 by Ta2O5.
- Our DFT cell has Ta on a Ti-labelled site of the ordered model; with Ti/Nb disorder the same count of electrons results (one per Ta), and screening showed
  the electron goes to host Nb/Ti either way (Ta spin share 0.085).

## 2026-12-05 11:29 — Dong et al. 2025 abstract obtained (Crossref)
- Dong, Liu, Jiang, Liang, Chu, Ma, Sun, Xie, "A stable fast-charging TiNb2O7 anode material enabled by strong Ta-O bonds", Rare Metals 44, 9822 (2025), doi 10.1007/s12598-025-03559-6.
- Abstract: Ta doping "improves the electrical conductivity, being successfully proved by experimental analyses", increases interlayer spacing, relieves volume strain
  (in-situ XRD); optimum "Ta0.1-TNO": 85.12 % capacity retention after 1500 cycles at 10C. Substitution site / conductivity numbers not in the abstract (paywalled).
- Relation to our work: independent experimental confirmation of the direction (Ta raises TNO conductivity). Their optimum x = 0.1 is set by cycling stability;
  our conductivity-vs-capacity optimum is x ~ 0.01-0.02 for conduction alone. Our work supplies the mechanism (free small polaron, not bound to Ta) and the
  synthesis-atmosphere condition (compensation by Ti vacancies), which the abstract does not address.

## 2026-12-05 11:30 — Method check: our polaron barrier method vs literature
- No published polaron energies found for Nb2O5 / Ti2Nb10O29 / other Wadsley-Roth phases besides Griffith 2019 for TNO (0.101 eV trap, already compared).
- Review (Reticcioli/Franchini, arXiv 1902.04183): DFT+U localizes on one site and gives LARGER hopping barriers than hybrid DFT -> our mobility is conservative.
- BiVO4 DFT+U benchmark (arXiv 1808.02507): linear interpolation (LERP) 257 meV vs NEB 247 meV vs CDFT 217 meV -> our linear-path barrier (0.112 eV) is an upper bound
  likely within ~5-20 % of NEB. Both effects push the true mobility up, i.e. our conductivity estimates are on the low side (consistent with Voskanyan's 13 S/cm being ~100x above our model).

## 2026-12-05 11:32 — Summary figure figures/fig_summary.png (make_summary_fig.py): (a) dopant share vs pre-set 0.25 rule, (b) fraction of Ta electrons kept vs dmu_O, (c) pristine vs 1 %/5 % Ta, air and Ar 900 C (Ta: sensitivity range; pristine Ar from preliminary E_VO).

## 2026-12-05 11:33 — Kinetics: when are the Ti vacancies set? (order of magnitude)
- Proxy for cation diffusion: 93Nb tracer in rutile, D = 4.7e-7 m2/s exp(-244 kJ/mol / RT) (Sheppard et al., J. Phys. Chem. B 2007; interstitialcy, compared with 44Ti self-diffusion).
  Diffusion length sqrt(Dt): 900 C 4 h ~0.3 um; 1100 C 12 h ~3 um; 1200 C 24 h ~10 um (see printed values).
- Reading: in a standard solid-state calcination (1100-1200 C, 12-24 h) cation defects equilibrate through micron-size particles; a later few-hour 900 C anneal
  changes them only in the outer ~0.3 um. So the Ti-vacancy content is set at the CALCINATION temperature and atmosphere and frozen on cooling.
- Consequences: (1) compensation should be evaluated at 1100-1200 C (fewer vacancies than at 900 C in the same gas: 3-47 % of Ta electrons kept in air at 1100 C
  vs 0.3-8 % at 900 C) -> our 900 C air numbers are pessimistic. (2) To keep the most Ta electrons, do the high-temperature calcination itself in Ar/N2,
  not only a final anneal. (3) TNO is not rutile; this is a proxy, factor-10 uncertainty in D changes lengths by ~3x, conclusion unchanged.

## 2026-12-05 11:34 — "Ta-Ta interaction": the 1.43 eV is mostly a reference effect, not clustering
- E(B), the 1-Ta reference, is an SCF at geometry A (relaxed for the Ta donor WITHOUT its electron), nspin 2. E(D) is fully relaxed WITH its 4 electrons.
  So E(D) - [E(P) + 4(E(B) - E(P))] = -1.43 eV (-0.36 eV per Ta) mainly contains the electron-induced lattice relaxation that B lacks. No evidence for Ta clustering
  from this; a direct test would need two Ta cells at different separations (not planned).
- Consequence: the relaxed D already contains part of the polaron-like lattice relaxation, so the "+polaron" correction (+4 x 0.116 eV) may partly double count.
  The "raw" values (no polaron correction) are then the cautious bound. Electrons kept at x = 0.05: raw, no O2 corr: air 900 C 2.7e-2, Ar 0.30; raw + O2 corr: air 9.5e-4, Ar 1.1e-2; H2 always 1.0;
  raw + O2 corr is the most pessimistic. The sensitivity analysis already included polaron gain = 0, so the robustness statement (>= 6000x pristine in air) stands.

## 2026-12-05 11:36 — Lab-testable fingerprints (fingerprints.py)
- Seebeck (Heikes, small polarons on 2 Nb sites per f.u., spin factor 2): S = -(k/e) ln[2(1-c)/c], c = n/2. Independent of mobility -> tests the compensation
  prediction directly. Predicted room-T S: Ta 1 % air-made -630 to -1010 uV/K; Ta 5 % air -590 to -980; Ta 1 % Ar -520 to -800; Ta 5 % Ar -400 to -760;
  Ta 5 % H2 (all kept) -375 uV/K. Check value Li0.25TiNb2O7: -227 uV/K. Negative sign = electrons (n-type).
- Temperature dependence for Ta-doped (frozen carriers): sigma T ~ exp(-Ea/kT), Ea ~ 0.11 eV (polaron hop): sigma(400 K)/sigma(298 K) ~ 2.1, sigma(200 K)/sigma(298 K) ~ 0.2.
  Pristine (no donors): carriers across the ~3 eV gap or from unknown defects -> much steeper (Ea ~ 1 eV or more). A ~0.1 eV activation energy in Ta-doped samples
  would confirm hopping polarons as the carriers.

## 2026-12-05 11:37 — final_analysis.sh now regenerates everything; design map shows pristine (combined model, computed E_VO, prelim.): passes through measured 1e-9 S/cm in air, ≥1e5 below Ta-doped up to Ar; H2 end still too low vs 13 S/cm measured (unrelaxed E_VO). make_figures.py fixed to use the env python; fig_compensation now final (no PRELIMINARY).

## 2026-12-05 11:38 — O-vacancy energy vs literature; why the isolated-vacancy model fails only for strong reduction
- Literature (no TNO value found): neutral V_O in rutile TiO2, screened-exchange hybrid, +5.7 eV O-rich (arXiv 1207.2579). Our unrelaxed TNO value 5.98 eV raw
  (5.75 with polaron gain) is consistent; relaxation lowers it, and Nb5+ is easier to reduce than Ti4+, so a relaxed TNO value somewhat below 5.7 eV is expected.
- Calibration to Voskanyan's Ar/1400 C delta = 0.16 needed E_VO ~3.6 eV, i.e. much easier O loss at LARGE delta than isolated vacancies give.
  Physical reason (known for Wadsley-Roth / Nb oxides): large O deficiency is taken up by crystallographic shear (block-size change, e.g. towards Ti2Nb10O29-type
  structures and reduced shear phases), not by isolated vacancies. Our dilute point-defect model therefore underestimates pristine conductivity under strong
  reduction (H2), but is the right picture at small delta (air, Ar at 900 C), where it reproduces the measured 1e-9 S/cm.
- Consequence for the claims: air/Ar comparison stands; the H2 case is described from experiment (pristine 13 S/cm, Voskanyan) plus "Ta electrons all kept",
  and we do not claim a large Ta advantage after strong H2 reduction.

## 2026-12-05 11:45 — ABSTRACT.md drafted (all numbers from entries above; H2 statement pending vo relax).

## 2026-12-05 12:06 — Report consistency pass: all numbers in REPORT_DRAFT.md traced to RESULTS.md; fixed: screening atoms fixed (not relaxed), median/worst wording, O-vacancy status, calcination-in-Ar rule, shear/kinetics limits; added 3.10 (tests).

## 2026-12-05 12:14 — Alternatives (anion donors) and the physical reason Ta works
- Literature: no F-doped TNO study found (searched). Anion donors (F on O) were NOT screened by us: listed as future work.
  Note: compensation by Ti vacancies is set by the electron count / oxygen chemical potential, not by the dopant's chemistry, so any donor (F included) faces the
  same atmosphere dependence. What distinguishes donors is whether the electron goes to the host: Ta passes, W/Mo/extra Nb do not.
- Why Ta and not the others (qualitative, consistent with the computed spin shares):
  * An extra electron sits wherever the empty d level is LOWEST. Host conduction band = Nb 4d (and Ti 3d).
  * Ta 5d lies HIGHER than Nb 4d (5d orbitals are more extended -> stronger antibonding with O; experimental gaps Ta2O5 ~4.0 eV vs Nb2O5 ~3.4 eV, mostly a higher
    conduction band). So the electron leaves Ta for the host: shallow donor (share 0.085).
  * Mo6+ and W6+ on Ti (neutral cells, 2 extra electrons, total magnetization 2 checked for Mo) have a higher ionic charge, which pulls their d levels DOWN below the host band:
    the electron stays (Mo 0.80, W 0.54-0.73). W 5d is higher than Mo 4d, matching W's lower share (0.54-0.73 < 0.80).
  * Extra Nb on a Ti site: its 4d level equals the host's, plus the local +1 charge of Nb5+ on a Ti4+ site attracts the electron -> trapped (0.66).
  * Same trend is known in TiO2-based conductors: Ta and Nb are effective n-type dopants there because Ti 3d is the lower band.
- So the dopant rule is "pentavalent with a d level above the host band": Ta is the natural choice for a Nb-based host. This explains the screening result physically.

## 2026-12-05 12:15 — CORRECTION: Cui 2023 (W-doped TNO) removed as supporting evidence
- Cui's composition W0.06Ti0.91Nb2O7 is charge-balanced by built-in Ti vacancies (0.06x6 + 0.91x4 + 2x5 = 14.00), so nominally it has NO free donor electrons;
  and our own screening finds W electrons trapped on W (share 0.54-0.73). Its 1e4x gain over pristine therefore does not test our partial-compensation picture
  (origin unclear: O loss during synthesis, deviation from nominal composition, or W-related states). Earlier entries (2026-12-03, 12-04 11:55) used it as support;
  that was not justified.
- The three independent experiments now cited: Griffith 2019 (Li0.25TiNb2O7 conductivity at known electron count, matches our mobility), Voskanyan 2022
  (H2-reduced TNO, our mobility is conservative), Dong 2025 (Ta doping raises TNO conductivity, measured). Cui kept as a side note with the caveat.
  Updated REPORT_DRAFT (3.5, 3.6, conclusion, refs), WEAK_POINTS, SUMMARY_FOR_DEV. Conclusions unchanged; the air-case support is now the model's
  reproduction of air-made pristine (1e-9) plus Dong 2025.

## 2026-12-05 12:25 — scf_vo16 done (unrelaxed, O between Nb and Ti): E = -10252.49985856 Ry, 714 e, JOB DONE -> E_VO(0) raw 5.74 eV (0.24 eV below O12 Nb-Nb). scf_vo26 (Ti-Ti) started 12:23. Still unrelaxed screen values.

## 2026-12-05 12:27 — Project page published (private artifact): https://claude.ai/artifact/ALywAqZ5eZEvLnjSzDWxru, source site/index.html + figures. Marked pending for the O-vacancy relax; republish to the same URL when final.

## 2026-12-05 12:46 — Input check: oxygen chemical potential vs NIST-JANAF (Shomate, Chase 1998)
- Δμ_O(T, 1 atm) = ½[H(T)−H(0) − T S(T)] for O2 from the NIST Shomate fit (H(298)−H(0) = 8.683 kJ/mol) vs our Reuter–Scheffler table + linear extrapolation:
  800 K −0.851 vs −0.850; 1000 K −1.100 vs −1.100; 1173 K −1.321 vs −1.316; 1373 K −1.582 vs −1.566; 1673 K −1.984 vs −1.941 eV.
  Our values are within 0.005 eV at 900 C and 0.016 eV at 1100 C (0.04 eV at 1400 C): negligible against the 0.5 eV sensitivity band.
- H2/H2O buffer: ΔfG(H2O, g) from NIST Shomate (H2O, H2, O2) = −182.9 kJ/mol at 1173 K (we used −176) and −171.6 at 1373 K.
  Effect on Δμ_O at H2O/H2 = 1e-3: −3.91 vs our −3.84 eV (900 C), −4.16 vs −4.21 (1100 C). ≤ 0.07 eV; all Ta electrons are kept under H2 either way.
- Decision: keep the code values (differences far below other uncertainties); this entry documents the check.

## 2026-12-05 13:06 — LIT_TABLE.md: reported conductivities of modified TNO vs our Ta prediction. Our air-made Ta median (~1e-3) is at the level of vacuum-annealed and V-doped TNO (~1e-3, both vs ~1e-11 pristine), below H2-reduced (13 S/cm): plausible, not extreme. New lead: V5+-doped TNO reported ~1e-3 S/cm (CEJ 2021, snippet only); V was not screened by us.

## 2026-12-05 13:26 — Calcination temperature: literature check and its effect on compensation
- Literature TNO solid-state synthesis: Griffith 2019 pellets in air at 1623 K (1350 C) for 96 h, furnace cooled; RSC J. Mater. Chem. A 2025 compositional study 1000 C in O2;
  solid-state kinetics study (Choi) 800-1400 C. Our recipe's 1100-1200 C, 12-24 h is inside the usual range.
- Ta electrons kept at x = 0.01 vs calcination T (both corrections bracketed, dilute model, equilibrium at that T):
  900 C air 1-27 %, Ar 12-99 %; 1100 C air 10-93 %, Ar 81-100 %; 1200 C air 24-100 %, Ar ~100 %; 1350 C air 65-100 %, Ar 100 %.
- With the kinetics estimate (cation defects set at the calcination T), standard high-T synthesis keeps MOST of the Ta electrons at 1 % Ta, even in air.
  Our earlier "air 900 C" numbers (0.3-8 % kept at 5 % Ta) are therefore a pessimistic bound.
- Remaining risk: slow cooling in air through ~900-1000 C, where cation diffusion is still ~0.1-0.3 um per hour, can add Ti vacancies near the particle surface.
  Recipe change: calcine at 1200-1350 C and cool in Ar, or cool quickly.

## 2026-12-05 13:46 — Cooling model: where Ti vacancies freeze during furnace cooling (cooling.py)
- Freezing temperature T_f: the remaining cation diffusion length during linear cooling from 1350 C equals the particle radius (Nb-in-rutile D as proxy).
  Ta electrons kept at 1 % Ta, evaluated at T_f in the cooling gas:
  | particle radius | cooling | T_f | air | Ar |
  |---|---|---|---|---|
  | 0.2 um | 2-20 K/min | 970-1090 C | 2-90 % | 30-100 % |
  | 1 um | 2-20 K/min | 1150-1310 C | 20-100 % | ~100 % |
  | 5 um | any | ~1350 C (calcination T) | 70-100 % | 100 % |
- Reading: for micron particles, cooling in air keeps 20-100 % (much better than the 900 C bound); cooling in Ar keeps essentially all.
  Nanoparticles (good for rate) freeze lower and lose more in air: for nano-TNO, Ar cooling matters most. Fast cooling raises T_f and helps in either gas.
- Proxy diffusion coefficient (rutile, Nb tracer) carries a factor ~10 uncertainty -> T_f shifts by ~50-80 C; the qualitative ranking (Ar > fast air > slow air, big > small) is robust.

## 2026-12-05 14:00 — O-vacancy screen complete: Ti-Ti bridging O (O26) is the easiest; relax_vo26 started 13:56
- Unrelaxed E_VO(0) raw: O12 (Nb-Nb) 5.98, O16 (Nb-Ti) 5.74, **O26 (Ti-Ti) 5.14 eV** (scf_vo26 E = -10252.54341779 Ry, 714 e, JOB DONE). relax_vo26 started 13:56 (same 1 mRy stop rule).
- With O26 (still unrelaxed, upper bound): Schottky check +5.0 eV (passes).
  * Two-temperature model (V_O refills to 900 K): pristine air-made 1e-8 - 2e-7 S/cm (measured ~1e-9: model ~10-200x high); Ta 5 % 3e-4 - 8e-3 -> gain 2.5e4 - 6e4 in air/Ar.
  * One-temperature model: pristine air-made 4e-6 - 4e-5 S/cm, i.e. 1e3-1e4x above the measured insulator -> this variant FAILS the reality check and is discarded.
    (Even there, Ta gain is 50-380x in air/Ar.)
  * H2 900 C: pristine 2e-4 - 0.1 S/cm (model) vs 13 S/cm measured; Ta adds x1.4-x400. Strong-reduction limit of the point-defect model (shear structures) as noted.
- The relaxed O26 energy will be lower -> pristine values rise. If the two-T model then overshoots the measured 1e-9 for air-made pristine, the V_O quench temperature
  (900 K assumed) is too high: O diffusion is fast, so refilling continues lower. Plan: treat the quench T as the one parameter fixed by the measured pristine value,
  then report the Ta gain at that calibration (stated as calibration, not prediction).
- Report wording to change: lower bound of the air/Ar gain "500x" -> state per model: two-T (passes the pristine check) >= 2.5e4x; all variants >= 50x.

## 2026-12-05 14:05 — relax_vo26 stopped cleanly at 10 % battery (guard 14:00, 'stopped by user request', restart files written); vo.py waits for AC >= 12 % and resumes as relax_vo26_r2.

## 2026-12-05 14:05 — Calibrated two-temperature model (vo_analysis.calibrate_Tq), with the O26 vacancy (unrelaxed, prelim.)
- One free parameter, the O-vacancy quench temperature T_q, fixed by the measured air-made pristine value (1e-9 S/cm, 900 C anneal):
  T_q = 721 K (+pol) / 832 K (+pol+O2), i.e. 450-560 C, a plausible temperature for oxygen exchange to stop during cooling.
- At that calibration (stated as calibration, not prediction): Ta 1 % air-made 2e-4 - 5e-3 S/cm vs pristine 1e-9 -> x2e5 - x5e6;
  Ar: Ta 1 % 2e-3 - 2e-2 vs pristine 5e-9 - 8e-9 -> x3e5 - x4e6. 5% H2: model pristine 6e-5 - 1e-4 (measured 13 S/cm: point-defect model fails at strong reduction).
- Will be rerun automatically with the relaxed O26 energy (final_analysis.sh includes vo_analysis).

## 2026-12-05 14:14 — Report 3.6 rewritten with the O-vacancy screen, model reality check (one-T discarded), calibrated two-T result; headline range unified to 10^3-10^6x in all documents.

## 2026-12-05 14:26 — V-on-Ti screen PREPARED (not run; starts only after vo.py finishes, one pw.x at a time)
- Why: V5+-doped TNO reported ~1e-3 S/cm (CEJ 2021, snippet). V is pentavalent like Ta, but by our level argument V 3d lies LOW (V2O5 gap ~2.3 eV), so we expect V to keep its electron (deep).
  Prediction stated before running: dopant spin share > 0.5 (fail). If V passes, the "d level above host band" rule is wrong and V becomes a candidate.
- Inputs: screen_V_Ti.in (copy of screen_Ta_Ti.in with V on the same site, same 30-atom cell, k 3x3x3, nspin 2, same rule share < 0.25),
  U(V 3d) = 3.25 eV (common PBE+U value for V, e.g. Materials Project; choice stated beforehand), plus screen_V_Ti_rho640.in (ecutrho 640 Ry: the V PAW file suggests ~645 Ry).
- Pseudopotential: V.pbe-spnl-kjpaw_psl.1.0.0.UPF (pslibrary 1.0.0, PAW, PBE, Z_val 13, A. Dal Corso 2018) from pseudopotentials.quantum-espresso.org, copied to pseudo/.
  Electron count: same as Ta (13 valence) -> 241.

## 2026-12-05 15:06 — Check: in the relaxed 4-Ta cell D, the 4 extra electrons are not on Ta (occ_check.py, Hubbard Tr[ns])
- Ta 5d occupation in D: 2.79-2.85 (4 sites). Ta in the ionized-donor cell relax_TaTi_ion_sc (tot_charge +1, no extra electron): 2.818.
  So each Ta holds <= 0.03 e of the extra charge: the donated electrons left Ta, consistent with the 30-atom screen (share 0.085) and the 90-atom polaron runs.
- Host d occupation gain D - P: Nb +0.94 e over 18 sites (max +0.11 per site), Ti +0.16 e over 5 sites. The rest of the 4 e is in O-hybridized band states that
  the ortho-atomic d projectors only partly capture (delocalized, nspin 1, as intended for cell D).
- (Ta vs the Ti it replaced, +0.8 per site, is NOT an electron count: different elements have different covalent baselines; the ionized-cell Ta is the correct baseline.)

## 2026-12-05 15:25 — Input check: polaron attempt frequency vs TNO Raman modes
- Our nu = 13 THz (= 434 cm-1, two-parabola model of our own polaron distortion).
- Measured TNO Raman bands (MRS Fall 2024 abstract CH04.15.02, provisional): 538 and 647 cm-1 (TiO6 corner/edge sharing) = 16.1 and 19.4 THz; 884 and 998 cm-1 (NbO6) = 26.5 and 29.9 THz.
- Our effective frequency lies just below the metal-oxygen stretching region, as expected for an effective polaron frequency that also includes softer modes.
  Using the stretching modes instead would raise nu (and mobility) by x1.2-x2.3, inside the x3 mobility band of the sensitivity analysis and in the conservative direction.

## 2026-12-05 15:45 — Summary figure panel c: pristine bars now from the calibrated two-temperature model with the best computed O-vacancy energy (air = 1e-9 by construction, Ar ~6e-9-8e-9). Project page republished.

## 2026-12-05 16:28 — relax_vo26 resumed as relax_vo26_r2 at 16:26 on AC (restart_mode 'restart', 714 e, 89 atoms). Stop rule covers it (accept_watch relax_vo*).

## 2026-12-05 17:09 — Presentation deck (10 slides, speaker notes) published as private artifact https://claude.ai/artifact/S34cwbErsgcfSBNKDRNQ8Y; source copied to deck/project. Numbers as in REPORT_DRAFT; update after relax_vo26.

## 2026-12-05 20:14 — relax_vo26_r2: first SCF E = -10252.54341867 Ry (matches scf_vo26 to 1e-6 Ry), initial total force 0.089 Ry/bohr (small: modest relaxation expected). BFGS step 2 running.

## 2026-12-05 20:21 — V screen chained: v_screen.py (launchd isef.vscreen) waits for 'VO COMPLETE' and no pw.x, then runs screen_V_Ti and screen_V_Ti_rho640 via ta_ti_sc.run. Started and sleeping; still one pw.x (relax_vo26_r2).

## 2026-12-05 20:26 — REPORT.md: final report in prose (from REPORT_DRAFT + all later entries). Only the relaxed O-vacancy value is pending.

## 2026-12-05 20:45 — Ti-vacancy SITE check queued (vac_site_screen.py, launchd isef.vacsite; after V SCREEN COMPLETE)
- relax_comp_C used the Ti site farthest from the 4 Ta (site 2, 5.17 A); never compared with others. Remaining Ti sites by nearest-Ta distance:
  1 and 31: 3.65 A; 32 and 62: 4.80 A; 2: 5.17 A.
- Prediction (stated before running): the site nearest Ta is lower than site 2 by 0.1-0.5 eV (V_Ti- attracted to Ta+), i.e. compensation somewhat stronger than computed.
- Protocol: unrelaxed SCF ranking (nspin 1, conv 1e-6, same geometry recipe as C/D) of sites 2 (reference), 1, 32.
  Rule: a site > 0.1 eV below site 2 gets a full relax (same stop rule) and the reaction energy is recomputed.
- Chain now: relax_vo26_r2 (running) -> V screen (2 runs) -> vacancy-site screen (3 SCFs). One pw.x at a time.

## 2026-12-05 21:43 — relax_vo26_r2 step 2: E = -10252.54976487 Ry (-6.3 mRy vs step 1) -> E_VO(0) raw ~5.05 eV (still relaxing). Calibrated air/Ar Ta gain unchanged in order of magnitude (see vo_analysis output).

## 2026-12-06 04:03 — relax_vo26_r2 step 4: E = -10252.56025130 Ry; step drops 6.3, 4.8, 5.7 mRy (not yet near the 1 mRy rule); E_VO raw now ~4.91 eV. Calibrated Ta gain in air/Ar unchanged in order of magnitude.

## 2026-12-06 05:44 — DECISION: relax_vo26 stopped early (deviation from the 1 mRy stop rule, documented)
- relax_vo26_r2 after 4 BFGS steps: E = -10252.56025130 Ry, E_VO(0) raw 4.91 eV; step drops 6.3, 4.8, 5.7 mRy (slow; might need ~1 more day).
- Reason: this number only matters for the strong-H2 case, where the isolated-vacancy model is known to be inadequate (shear structures). In air/Ar the calibrated
  Ta gain did not change across steps (x1e5-x5e6). The Ti-vacancy SITE screen (queued) tests the main air/Ar conclusion and is the better use of compute now.
- Done: relax_vo26_r2.accepted written with this reason (so the pipeline treats it as done), clean stop requested (vo26_relax.EXIT; restart files kept).
  E_VO is reported as an UPPER BOUND (partially relaxed). Can be resumed later with restart_mode.
- Next (automatic): VO COMPLETE -> V screen (screen_V_Ti, screen_V_Ti_rho640) -> Ti-vacancy site screen (scf_compv2, 1, 32).

## 2026-12-06 05:48 — screen_V_Ti started 05:47 (30 atoms, 241 e as for Ta, ortho-atomic U). Prediction on record: V keeps its electron (share > 0.5). ~1 h; then screen_V_Ti_rho640, then the Ti-vacancy site screen.

## 2026-12-06 06:04 — share.py: automated dopant-share calculation (rule from screen_donors.py header); reproduces Ta 0.085 and Mo 0.797 from the existing outputs. Will score the V screen identically.

## 2026-12-06 07:04 — V screen: first attempt (screen_V_Ti) stuck at SCF accuracy ~1e-3 Ry for 20+ iterations (35 total, total magnetization 1.00); stopped, output kept (screen_V_Ti.out + .stopped_note). Rerun as screen_V_Ti_mix: same physics, gentler mixing (beta 0.1, local-TF, maxstep 200). Started 07:04. A hard-to-converge SCF itself hints at competing localized states on V.

## 2026-12-06 07:23 — Unconverged first V attempt (screen_V_Ti, iteration 35, accuracy ~1e-3 Ry): dopant share 0.842 (V moment 1.08, next Nb6 0.08), i.e. electron sitting on V, consistent with the prediction (deep). NOT a result: waiting for the converged rerun (screen_V_Ti_mix).

## 2026-12-06 08:23 — V-on-Ti screen: NOT converged in two attempts -> reported as indicative only
- screen_V_Ti (beta 0.3): stuck at ~1e-3 Ry after iteration ~15 (35 total). screen_V_Ti_mix (beta 0.1, local-TF): stuck at ~7e-3 Ry (42 total).
- In every late iteration of both runs the extra spin sits on V: dopant share 0.84 / 0.87 (V moment 1.07-1.08, next metal 0.07-0.08).
  Ta, W, Mo and Nb screens all converged with the original settings; V's failure to converge is consistent with a localized V4+ state competing with others.
- Reading (indicative, not a pass/fail by the rule since unconverged): V behaves like a DEEP donor (electron on V), as predicted beforehand from the d-level argument.
  So the reported V-doped TNO conductivity (~1e-3 S/cm, CEJ 2021) likely has another origin (interstitial V or O loss during synthesis).
- Decision: stop here (side test) and give the compute to the Ti-vacancy site screen, which tests the main conclusion. Outputs and notes kept.

## 2026-12-06 10:04 — Vacancy-site screen: reference done; decision rule REVISED before seeing sites 1 and 32
- scf_compv2 (vacancy at site 2, unrelaxed): E = -12284.24641945 Ry, equal to the first SCF of relax_comp_C (-12284.24642060) -> protocol consistent.
- Relaxation energy of the compensated cell at site 2: E(relaxed C) - E(unrelaxed) = -6.65 eV (most of it in the first BFGS move: r2 started at -12284.62 Ry).
- Consequence: with relaxation energies of several eV, unrelaxed site differences of a few tenths of an eV can be reversed by relaxation, so the unrelaxed screen
  only ranks sites coarsely. REVISED RULE (written before sites 1 and 32 are known): fully relax the site nearest Ta (site 1) unless its unrelaxed energy is
  > 1 eV ABOVE site 2; also relax site 32 if it is below site 2 unrelaxed. Then recompute dE with the relaxed energies. Old rule (> 0.1 eV below) superseded.

## 2026-12-06 10:04 — vac_site_relax.py chained (launchd isef.vacrelax): after VAC SITE SCREEN COMPLETE it applies the revised rule automatically and relaxes site 1 (and 32 if lower) as relax_comp_Cv<site> with the same settings; accept_watch 1 mRy rule applies. ~1 day per relax.

## 2026-12-06 10:25 — NEW DIRECTION (Dev's choice): fluorine (F on O) vs Ta. Quick ~1-day verification queued first
- Literature: TiNb2O6F made in one patent (US 12,559,430, with carbon coating); no peer-reviewed study of F in TNO, its electrons, or compensation (two searches).
- Why F: anion donor, one electron per F; F has no d orbitals, so the electron cannot stay on the dopant (the failure mode of W/Mo/V); light; removes no Ti couple.
- Capacity, same donor-electron count: 0.01 e/f.u. Ta -0.78 % vs F -0.21 %; 0.05: Ta -3.85 % vs F -1.04 %; 0.10: Ta -7.56 % vs F -2.08 % (capacity.py). F costs ~3.7x less.
- Quick verification (runs after the Ti-vacancy site screen, before the long site-1 relax):
  1. f_screen.py: F on O12/O16/O26, unrelaxed SCF nspin 1 (721 e) -> F site preference (~4.5 h).
  2. f_nn.py: electron seeded on the Nb nearest F (bonded, ~1.8 A) vs the farthest copy of the same Nb site (~4.2 A; the cell's tripled axis is short,
     so "far" is only ~4 A, a stated limit). Rule as for Ta: |dE| < 0.03 eV -> free. ~6 h.
  Pass = F electron free like Ta, at ~1/4 of the capacity cost. Then the full comparison: compensation cells for F (4 F, with/without a Ti vacancy, relaxed), ~2 days.
- F pseudopotential: F.pbe-n-kjpaw_psl.1.0.0.UPF (pslibrary 1.0.0 PAW, Z 7; suggested rho cutoff ~316 Ry vs our 240: cutoff check planned).

## 2026-12-06 10:30 — Dev's rules for the fluorine study; automated decision chain
- Dev: keep Ta (saved as git tag ta-result-2026-12-06). If within a week fluorine is not FOR SURE better than Ta and pristine, drop it and return to Ta.
  All simulations must be done by Sunday 2026-12-13 (interpreted as next Sunday; Dev told to correct if today was meant).
- Criteria fixed before any F result: (1) F electron free (binding test > -0.03 eV, seeded moments > 0.3); (2) compensation dE_F >= dE_Ta in all
  correction variants; (3) more conductivity than Ta at the same capacity cost and >> pristine. Any failure -> back to Ta.
- Chain (one pw.x at a time): vacancy-site screen (running) -> F site screen + binding test (f_screen.py, "F QUICK COMPLETE")
  -> f_full.py applies criterion 1; if PASS relaxes D_F and C_F (4 F: best O class x3 + second-best class; vacancy site 2 like Ta's C) -> "F FULL COMPLETE"
  -> vac_site_relax.py (Ta vacancy at site 1, revised rule). Estimated ~4 days of plugged-in compute: fits by Dec 13.

## 2026-12-06 11:44 — IMPORTANT (preliminary, unrelaxed): Ti vacancy next to Ta is 1.62 eV lower than at the far site
- scf_compv1 (vacancy at site 1, 3.65 A from Ta): E_unrel - E_unrel(site 2) = -1.619 eV (prediction was 0.1-0.5 eV lower: the effect is larger than expected).
- If the relaxation energy were the same, dE0 would be ~ -6.91 eV (vs -5.29) and Ta 1 % made in air would keep 0.02-0.5 % of its electrons (Ar 0.2-6 %),
  i.e. sigma ~3e-6 - 1e-4 S/cm, still ~3e3-1e5 x pristine but ~50x below the site-2 numbers. NOT final: site 1 is being relaxed next (relaxation at site 2 was 6.65 eV).
- Chain reordered so Ta's final number (the fallback) is done first: F quick check (site screen + binding) -> Ta site-1 relax -> F full (D_F, C_F).
- Fairness fix made BEFORE any F result: C_F now puts the Ti vacancy at the Ti NEAREST the F (f_comp.nearest_ti), the analogue of Ta's site 1, instead of site 2.

## 2026-12-06 12:03 — Synthesis dependence with the (preliminary) site-1 vacancy shift
- Ta 1 % electrons kept, equilibrium at the calcination T, both corrections bracketed:
  site 2 (computed):          900 C air 1-30 %, Ar 10-100 %; 1200 C air 20-100 %, Ar ~100 %; 1350 C air 70-100 %, Ar 100 %.
  site 1 (unrelaxed shift):   900 C air 0.02-0.5 %, Ar 0.2-6 %; 1200 C air 1-20 %, Ar 10-90 %; 1350 C air 5-50 %, Ar 50-100 %.
- Reading: if the near-Ta vacancy holds after relaxation, the synthesis condition matters MORE: hot calcination in argon keeps half or more of the
  Ta electrons, air at 900 C keeps almost none. The furnace finding becomes the central result. Final numbers after relax_comp_Cv1.

## 2026-12-06 12:41 — Ti-vacancy site screen COMPLETE (unrelaxed): vacancies are attracted to Ta
- E_unrel - E_unrel(site 2): site 1 (3.65 A from Ta) -1.619 eV; site 32 (4.80 A) -0.406 eV; site 2 (5.17 A) 0. Monotonic with distance to Ta
  (V_Ti- attracted to Ta+). scf_compv32 E = -12284.27624624 Ry, 712 e, converged.
- Prediction (0.1-0.5 eV lower near Ta) was right in sign, too small in size.
- Plan change under the Dec 13 deadline (documented): relax site 1 first (lowest by 1.2 eV); site 32 relax deferred until after the F full runs, done only if time remains.

## 2026-12-06 14:23 — scf_F12 done (F on Nb-Nb O, unrelaxed, nspin 1): E = -10312.03626648 Ry, 721 e, converged. scf_F16 started 14:18.

## 2026-12-06 16:03 — scf_F16 done (F on Nb-Ti O): E = -10312.06948862 Ry, 0.45 eV below F12 (Nb-Nb). scf_F26 (Ti-Ti O) started 15:57.

## 2026-12-06 18:03 — F site screen COMPLETE (unrelaxed, nspin 1, 721 e)
- E: F on O12 (Nb-Nb) -10312.036266, O16 (Nb-Ti) -10312.069489, **O26 (Ti-Ti) -10312.102404 Ry** -> F prefers the Ti-Ti bridging O (0.45 eV below O16, 0.90 below O12).
  Same site order as the O vacancy (O26 easiest to remove): F replaces the most weakly bound O.
- Binding test started (scf_F26_nn5 then nn35): electron seeded on the Nb nearest F (3.58 A; F's direct neighbours are two Ti) vs the far copy (6.50 A).
  Limit: this tests the nearest Nb, not the two Ti bonded to F; in TNO the polaron sits on Nb, so Nb is the relevant site.

## 2026-12-06 22:50 — F binding test, near half accepted as stalled-but-settled; chain fix
- scf_F26_nn5 (electron seeded on Nb5, 3.58 A from F): 31 SCF iterations, accuracy oscillating 1-3e-5 Ry (target 1e-6); last total energies changed < 2e-5 Ry
  (0.3 meV, 100x below the 0.03 eV rule). Accepted (scf_F26_nn5.accepted), energy -10312.07640629 Ry; Nb5 moment 0.88 (localized as seeded).
- Same acceptance applies to the far half (scf_F26_nn35, started 22:49) if it stalls the same way (rule written before its result).
- The chain crashed after the acceptance (ta_ti_sc.run expected a '!' line); restarted, nothing lost. ta_ti_sc.py fixed for future runs; f_full.E() reads the
  last SCF energy for accepted runs.

## 2026-12-07 01:53 — FLUORINE QUICK VERIFICATION: FAILS criterion 1 (F binds its electron). Back to Ta per Dev's rule.
- Binding test (F on O26, Ti-Ti bridging; 721 e; nspin 2; electron seeded with the same recipe on the nearest Nb vs the far copy):
  E(near Nb5, 3.58 A) = -10312.07640629 Ry, E(far Nb35, 6.50 A) = -10312.07164739 Ry (both accepted as stalled-but-settled, energies settled < 2e-5 Ry).
  **E(near) - E(far) = -0.065 eV** (Ta: +0.002 to +0.008 eV). Both electrons localized as seeded (moments 0.88 / 0.86).
- Rule fixed beforehand: > -0.03 eV = free; near lower by more than 0.03 eV = bound. F's electron is BOUND near F by ~65 meV (~2.5 kT at room T):
  a shallow trap, so fewer free carriers and a lower effective mobility than Ta's free electron.
- Physical reading: F- on an O2- site is a positive defect (+1 vs the lattice) sitting directly in the anion network; its Coulomb attraction holds the polaron on
  the nearby Nb. Ta5+ on Ti4+ is also +1, but the electron's preferred Nb sites are farther from the Ta site and screened (computed binding < 10 meV).
- Decision (Dev's rule: keep F only if FOR SURE better than Ta and pristine): F is not better than Ta -> fluorine dropped, the full F compensation runs
  are skipped (f_full.py will log criterion 1 FAIL and skip). Compute goes to Ta's last open item: relax_comp_Cv1 (Ti vacancy next to Ta), started 01:52.
- Caveats: one F site and one Nb pair, seeded unrelaxed geometry, "far" limited by the cell; a relaxed test could change the number by tens of meV,
  but would not make F clearly better than Ta, which is the bar Dev set.
- Side finding worth keeping: F's light mass makes it 3.7x cheaper in capacity, but its electron is bound; Ta's is free. Donor CHARGE LOCATION matters:
  a cation-site donor whose d level lies above the host band (Ta) beats an anion-site donor (F) that traps by Coulomb attraction.

## 2026-12-07 02:05 — comp_analysis.py now uses min(E(relax_comp_C), E(relax_comp_Cv1)) so the final Ta numbers update automatically when the site-1 vacancy relax lands (all downstream scripts read comp_analysis).

## 2026-12-07 06:03 — relax_comp_Cv1 (Ti vacancy next to Ta) after step 2: most of the 1.6 eV advantage disappears on relaxation (interim)
- Cv1: step 1 (unrelaxed) -12284.36542858 Ry (force 0.87), step 2 -12284.62798532 Ry.
- Site 2 at the comparable stage (first SCF after the first BFGS move, relax_comp_C_r2 start): -12284.62086 Ry -> site 1 lower by only 0.10 eV
  (unrelaxed it was 1.62 eV lower). Site 2 fully relaxed: -12284.73493355 Ry, still 1.46 eV below Cv1's current energy.
- Reading: the unrelaxed screen exaggerated the near-Ta preference; after relaxation the two sites may end within a few tenths of an eV.
  comp_analysis uses the lower relaxed energy automatically. Final after Cv1 meets the stop rule.

## 2026-12-07 08:43 — relax_comp_Cv1 step 3: E = -12284.69442119 Ry (-0.90 eV vs step 2), still 0.55 eV above site-2 relaxed C (-12284.73493). Relaxing.

## 2026-12-07 10:44 — relax_comp_Cv1 stopped cleanly at 10 % battery (10:24, after step 3: E -12284.69442119 Ry, force 0.152); resumed as relax_comp_Cv1_r2 on AC (restart_mode).

## 2026-12-07 11:23 — relax_comp_Cv1_r2 step 1 (overall step 4): E = -12284.70600687 Ry (-0.16 eV), 0.39 eV above site-2 relaxed C; tracking site 2's relaxation path closely (site 2 at its step 3/4: -12284.70404 / -12284.71198). The two sites look nearly equal after relaxation.

## 2026-12-07 13:43 — relax_comp_Cv1 step 5: E = -12284.71360942 Ry (-7.6 mRy), force 0.098 at step 4. Site 2 at the same stage (its step 4): -12284.71198 -> site 1 lower by only 0.02 eV; site-2 fully relaxed still 0.29 eV lower than Cv1 now. Converging toward equal energies.

## 2026-12-07 16:03 — relax_comp_Cv1 step 6: E = -12284.71981447 Ry (-6.2 mRy), force 0.065 at step 5; 0.21 eV above site-2 relaxed C. Still relaxing (rule: < 1 mRy per step).

## 2026-12-07 19:03 — relax_comp_Cv1 step 7: E = -12284.72346141 Ry (-3.6 mRy); 0.16 eV above site-2 relaxed C. Step drops 7.6, 6.2, 3.6 mRy: approaching the 1 mRy rule.

## 2026-12-07 21:43 — relax_comp_Cv1 step 8: E = -12284.72600693 Ry (-2.5 mRy); 0.12 eV above site-2 relaxed C. Drops 3.6 -> 2.5 mRy; rule 1 mRy.

## 2026-12-08 16:02 — FINAL: Ti vacancy next to Ta (site 1) relaxed -> same energy as the far site; Ta compensation result stands. All simulations done.
- relax_comp_Cv1_r2 accepted by the 1 mRy stop rule (08:13, last step -0.79 mRy), 712 e: E = -12284.73274015 Ry.
- Site 2 (far, used so far): -12284.73493355 Ry. **E(site 1) - E(site 2) = +0.03 eV** after full relaxation (unrelaxed it was -1.62 eV).
  The unrelaxed near-Ta preference was an artifact of the unrelaxed geometry; relaxed, the two sites are equivalent within our accuracy.
- comp_analysis uses the lower cell (site 2): dE0 = -5.29 eV raw (-4.83 +pol, -6.19 +pol+O2), unchanged. final_analysis.sh rerun (analysis_20261208_1601.txt),
  all figures regenerated. Site-32 relax not needed (its unrelaxed energy lay between sites 1 and 2).
- Status of the simulation programme (deadline Dec 13): Ta screen, polaron, binding, hop, compensation (2 vacancy sites), O-vacancy (partial, H2 case only),
  V (indicative, deep), F (fails binding) -> complete. No pw.x running; nothing queued.

## 2026-12-08 16:32 — Novelty check (targeted literature searches; not exhaustive, abstracts only)
- Found, related: Cl- doping of TNO with O vacancies + DFT (ACS Appl. Mater. Interfaces 2023, doi 10.1021/acsami.3c08524): anion doping of TNO is NOT new as an idea.
  N-doped TNO DFT with O-vacancy energies (cited in a PMC 2024 paper). Nb/Ta-doped TiO2 polaron DFT+U (analogous host). Griffith 2019 (polarons in Li-TNO).
  Dong 2025 (Ta-TNO experiment). Wadsley-Roth defect papers (MoNb12O33 2025, NaNb7O18).
- Not found: (1) a first-principles donor screen in TNO with an explanation of why Ta frees its electron; (2) a computed Ti-vacancy compensation of donors in TNO
  vs synthesis atmosphere/temperature/cooling; (3) an analysis of whether an anion donor's (F) electron is bound in TNO.
- So the novelty claims are "not found in our searches", not proven. Recommended: a full Google Scholar / Web of Science search before claiming "first".
