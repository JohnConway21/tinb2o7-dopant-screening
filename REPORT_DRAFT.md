# Ta-substituted TiNb2O7: a donor that adds mobile electrons — and the synthesis condition it needs

Draft written 2026-12-03 from RESULTS.md (the lab notebook; every number below is traced there).
Items marked **[PENDING]** wait for calculations that are running now.

## 1. Question
TiNb2O7 (TNO) is a fast-charging, safe Li-ion anode, but its electronic conductivity is very low
(~1e-9 S/cm). Can a substitutional dopant raise it, and why?

## 2. Method (one line each)
- DFT+U, Quantum ESPRESSO 7.5/7.6, PBE, PAW (pslibrary 1.0.0), ecutwfc 60 Ry / ecutrho 240 Ry, Gaussian smearing 0.01 Ry.
- Hubbard U (ortho-atomic): Ti 5.2, Nb 5.2, Ta 3.1 eV (Ta result checked at 5.2: unchanged).
- 90-atom supercell (Ti9Nb18O63, 3 x the 30-atom cell), k-mesh 2x1x2, all atoms relaxed.
- Extra electrons treated spin-polarized so they can localize as small polarons (seeded by a small local distortion).
- Neutral cells for the dopant (no charged-cell corrections needed for the dopant results).

## 3. Results

### 3.1 Pristine TNO: the extra electron is a small polaron
- One added electron localizes on a Nb site (spin 0.82 on Nb9) with local O displacement.
- Trap depth E(delocalized) − E(polaron) = **0.135 eV**. Independent DFT+U (Griffith et al., JACS 2019) found 0.101 eV.
- Hop to the next equivalent site (3.83 Å), linear-path estimate: barrier **0.112 eV** (upper bound).

### 3.2 Screening dopants (30-atom cell, rule fixed before results)
Does the dopant's extra electron go to the host (good: free to conduct) or stay on the dopant (bad)?
Share of the extra spin on the dopant: **Ta 0.085 (pass)**, W 0.54–0.73, extra Nb 0.66, Mo 0.80 (fail).
Ta pass robust to U(Ta) 3.1→5.2, cutoff 240→480 Ry and starting state (0.080–0.086).

### 3.3 Ta on Ti in the 90-atom cell (all computed)
| Quantity | Pristine | Ta on Ti | Reading (bands set beforehand) |
|---|---|---|---|
| Electrons donated per Ta | – | 1 | donor |
| Electron bound to Ta? (energy near − far) | – | +2.4 meV (5.1 vs 7.5 Å), +8 meV (3.3 vs 6.3 Å) | not bound (< 30 meV) |
| Polaron trap depth | 0.135 eV | 0.115–0.117 eV | no change (± 0.03) |
| Hop barrier | 0.112 eV | 0.106 eV | no change (± 0.03) |

So Ta adds one mobile electron per Ta and does not slow it down: conductivity rises in proportion to Ta content.

### 3.4 How much conductivity?
- Mobility from small-polaron hopping, mu = (a² nu / 6kT) exp(−E_a/kT), with the attempt frequency
  **nu = 13 THz computed from our own polaron geometry** (two-parabola model): **mu ≈ 1.6e-3 cm²/Vs** at 298 K.
- sigma = n e mu with n = x · 7.32e21 cm⁻³ for Ti(1−x)Ta(x)Nb2O7:
  x = 0.01 → 0.02 S/cm; 0.05 → 0.09 S/cm; 0.11 → 0.2 S/cm. Pristine ~1e-9 S/cm.
- **Check against experiment at the same electron count:** Li0.25TiNb2O7 (0.25 e per formula unit, electrochemical)
  measured 0.02 S/cm on a cold-pressed pellet, i.e. ~0.2–2 S/cm intrinsic (Griffith 2019). Our model gives 0.47 S/cm. Agreement.
- Second measurement: TNO reduced 1 h in 5% H2 at 900 °C (~0.02–0.07 e per formula unit) gave 13 S/cm (Voskanyan 2022), ~100x above
  our model for that electron count. Measured electron-doped TNO thus spans 0.02–13 S/cm; our estimate is at the conservative end.

### 3.5 The catch: compensation by Ti vacancies (synthesis atmosphere)
- Reaction tested (neutral cells): [4 Ta in 90-atom cell] + O2 → [same + 1 Ti vacancy] + TiO2.
  The vacancy takes the 4 donated electrons, which are then lost for conduction.
- **Final (both cells relaxed, same stop rule):** dE(dmu_O = 0) = −5.29 eV raw (−4.83 with polaron gain, −6.19 with O2 correction).
  Ta electrons are fully safe only below dmu_O ≈ −2.4 to −3.1 eV (H2-containing anneal). In air or Ar part of them is compensated.
- Experiment agrees in direction: air-made W-doped TNO reaches only ~1e-5 S/cm (Cui 2023) although uncompensated
  W would give ~0.1 S/cm by our numbers; H2-reduced or vacuum-annealed TNO rises by 8–10 orders (Voskanyan 2022; Inada 2019).
  Same known behaviour as Nb-doped TiO2 (conductive only when grown reducing).

- Compensation is partial (4 electrons per vacancy). At 5 % Ta made in air (900 °C) 0.3–8 % of the electrons survive → 3e-4–8e-3 S/cm;
  in Ar or air at 1100 °C 3–74 % survive → 3e-3–7e-2 S/cm. Pristine made the same way: ~1e-9 S/cm.
- **Robustness:** varying every uncertain input (polaron gain, O2 correction, mobility ×3, ±0.5 eV on the reaction energy, 1–10 % Ta),
  the worst air-made case is still ≥ 6000× pristine (median ~1e6×).

### 3.6 Fair comparison: same treatment, with and without Ta
- **Made in air:** pristine ~1e-9 S/cm; Ta-doped ~1e-5–2e-3 S/cm if only Ti vacancies are counted, but a model that also lets O vacancies
  refill on cooling (Ti vacancies frozen at 900 °C) gives little or no gain in air. **[PENDING: decided by computed V_Ti and V_O energies.]**
  Final: 0.3–8 % of Ta electrons survive in air at 900 °C → 3e-4–8e-3 S/cm at 5 % Ta, in line with measured air-made donor-doped TNO
  (W: 1.1e-5 S/cm vs 1e-9 pure, Cui 2023). With the two-temperature model the gain is ×400 (with polaron gain) or none (with the O2 correction too);
  the computed O-vacancy energy decides. **[PENDING: vo runs]** Matches air-made W-doped TNO (1e-5) and
  Dong 2025 (Ta-doped TNO, improved conductivity).
- **With an H2 anneal:** pristine already becomes conductive by losing oxygen (13 S/cm after 1 h, Voskanyan 2022). Ta then adds a fixed
  number of electrons on top, set by composition rather than by how far the reduction went.
  **[PENDING: O-vacancy runs]** will give how many electrons come from O loss vs from Ta at the same condition, and whether a milder
  anneal is enough with Ta (a window where Ta electrons survive but the lattice does not yet need to lose much oxygen).

## 4. Conclusion (current)
Ta⁵⁺ on Ti⁴⁺ is the only screened dopant whose extra electron goes to the host; that electron is a mobile small
polaron, not held by Ta, with unchanged trap depth and hop barrier. Predicted conductivity ~0.1 S/cm at 5% Ta
(about 8 orders above pristine) if the electrons survive, consistent with measurements on electron-doped TNO.
Made in air, Ti vacancies remove most of them, but the remainder still puts Ta-doped TNO orders of magnitude above
pristine made the same way. Design rule: a reducing (H2-containing) final anneal unlocks Ta's full effect; whether Ta helps much in air-made material is still model-dependent.

## 5. Limits
- DFT+U values depend on U (checked for Ta), small k-mesh (2x1x2), one supercell size.
- Hop barrier is a linear-path upper bound; same method for pristine and Ta, so the comparison holds.
- The mobility formula's 1/6 geometric factor and an isotropic average are approximations (factor ~3).
- Compensation cell has 4 Ta per 9 Ti (heavy doping): gives the sign and an approximate crossover, not an exact one.
- Ti/Nb site disorder of real TNO is represented by one ordered arrangement.
- Not measured in a lab by us. Experimental support: Ta-doped TNO reported to have improved electrical conductivity (Dong et al., Rare Metals 2025, doi 10.1007/s12598-025-03559-6; numbers not accessible).
