> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Ta-substituted TiNb2O7: a donor that adds mobile electrons — and the synthesis condition it needs

Draft written 2026-12-03, updated 2026-12-05, from RESULTS.md (the lab notebook; every number below is traced there).
Items marked **[PENDING]** wait for calculations that are running now.

## 1. Question
TiNb2O7 (TNO) is a fast-charging, safe Li-ion anode, but its electronic conductivity is very low
(~1e-9 S/cm). Can a substitutional dopant raise it, and why?

## 2. Method (one line each)
- DFT+U, Quantum ESPRESSO 7.5/7.6, PBE, PAW (pslibrary 1.0.0), ecutwfc 60 Ry / ecutrho 240 Ry, Gaussian smearing 0.01 Ry.
- Hubbard U (ortho-atomic): Ti 5.2, Nb 5.2, Ta 3.1 eV (Ta result checked at 5.2: unchanged).
- Screening: 30-atom cell, k-mesh 3x3x3, atoms fixed. Main results: 90-atom supercell (Ti9Nb18O63, 3 x the 30-atom cell), k-mesh 2x1x2, all atoms relaxed.
- Full settings and formulas: METHODS.md.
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
**Why Ta:** an extra electron goes to the lowest empty d level. Ta 5d lies above the host's Nb 4d band (Ta2O5's gap, ~4.0 eV, is wider than Nb2O5's, ~3.4 eV, mostly
from a higher conduction band), so the electron leaves Ta for the host. Mo⁶⁺/W⁶⁺ have higher charge, which pulls their d levels below the host band, and an
extra Nb on a Ti site has the host's own level plus a local positive charge: both keep the electron. Rule: a pentavalent donor whose d level is above the host band.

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
- Experiment agrees in direction: H2-reduced or vacuum-annealed TNO rises by 8–10 orders (Voskanyan 2022; Inada 2019).
  Same known behaviour as Nb-doped TiO2 (conductive only when grown reducing).

- Compensation is partial (4 electrons per vacancy). At 5 % Ta made in air (900 °C) 0.3–8 % of the electrons survive → 3e-4–8e-3 S/cm;
  in Ar or air at 1100 °C 3–74 % survive → 3e-3–7e-2 S/cm. Pristine made the same way: ~1e-9 S/cm.
- **Robustness:** varying every uncertain input (polaron gain, O2 correction, mobility ×3, ±0.5 eV on the reaction energy, 1–10 % Ta),
  the worst air-made case is still ≥ 6000× pristine (median ~1e6×).

### 3.6 Fair comparison: same treatment, with and without Ta
Combined defect model (Ta, Ti vacancies, O vacancies, polarons; charge balance n = x + 2[V_O] − 4[V_Ti]) with the computed Ti-vacancy reaction energy
and the computed O-vacancy energy. Three O sites screened (unrelaxed): Nb–Nb 5.98, Nb–Ti 5.74, **Ti–Ti 5.14 eV** (easiest; relaxation running **[PENDING]**).
- **Reality check decides the model variant.** Freezing everything at the 900 °C anneal (one temperature) predicts air-made pristine TNO at 1e-5 S/cm,
  10,000× above the measured insulator, so that variant is discarded. Letting O vacancies refill while cooling (two temperatures) gives 1e-8–2e-7 S/cm,
  close to the measured 1e-9. Schottky-type check dE_Ti + 2E_VO = +5.0 eV, positive as required.
- **Calibrated:** the one free parameter, the temperature where O vacancies stop refilling, is fixed by the measured air-made pristine value.
  This gives 450–560 °C, a plausible value. At that calibration 1 % Ta beats pristine by 2×10⁵–5×10⁶ in air and 3×10⁵–4×10⁶ in Ar.
- **Range we quote: 10³–10⁶×** in air or Ar. The low end is the worst case of the full sensitivity analysis; the high end is the calibrated model.
  Even the discarded variant gives ≥ 50×. Agrees with Dong 2025 (Ta-doped TNO, conductivity improved, measured).
  Side note, not used as support: air-made W-doped TNO measured 1.1e-5 vs 1e-9 S/cm (Cui 2023), but its formula W0.06Ti0.91Nb2O7 is charge-balanced by built-in
  Ti vacancies and our screening finds W electrons trapped on W, so the origin of that gain is unclear.
- **After a strong H2 anneal:** pristine itself conducts (13 S/cm measured, Voskanyan 2022). Our isolated-vacancy model underestimates this, because large O loss
  in Wadsley–Roth oxides goes into shear structures. So we make no quantitative claim for Ta after strong H2 reduction, beyond "all Ta electrons are kept".

### 3.7 How much Ta? Capacity cost and the optimum
- Each Ta costs capacity: heavier atom, one Ti⁴⁺/³⁺ redox couple removed and one d state pre-filled.
  Theoretical capacity 387.7 mAh/g → −0.8 % (1 % Ta), −3.9 % (5 %), −7.6 % (10 %).
- In air- or Ar-made material compensation saturates the gain: 10× more Ta gives < 2× more conductivity.
- **Optimum for conduction: 1–2 % Ta** (median > 100,000×, worst case ~6000× pristine conductivity, for < 2 % capacity). More Ta only pays with a reducing anneal,
  or for other reasons (Dong 2025 find better cycling stability at 10 % from strong Ta–O bonds).

### 3.8 What it means for fast charging
- Lithium uptake needs Li⁺ and e⁻ to move together; the slower one sets the pace (ambipolar transport).
  Li⁺ conductivity of TNO at room temperature, from measured diffusion coefficients (1e-13–1e-11 cm²/s): ~5e-10–2e-7 S/cm.
- Pristine (1e-9 S/cm) is electron-limited at the start of lithiation. With Ta, even the worst case (6e-6 S/cm at 1 % Ta, air) leaves Li⁺ as the only limit:
  **Ta removes the electronic bottleneck.** Estimated speed-up of the initial lithium uptake: 1.5–230×, depending on the Li⁺ diffusion value.
- Lithiation itself makes TNO conductive (+7 orders, Griffith 2019). Ta works like a permanent small "pre-lithiation" that is there even when
  the anode is fully emptied, which is the state where fast charging starts.

### 3.9 Can it be made?
- Ta dissolves in TNO: TiNb1.8Ta0.2O7 is single-phase TNO by XRD (US 9,806,338, ORNL); Ta⁵⁺ and Nb⁵⁺ have the same ionic radius (0.64 Å).
- **Key detail:** Ta must replace **Ti**, not Nb. Ta-for-Nb has the same charge and adds no electrons (the patent's material performs "similar to TNO").
  Recipe: Ti(1−x)Ta(x)Nb2O7, i.e. take TiO2 out and put Ta2O5 in. Full recipe and a falsifiable prediction table: SYNTHESIS_RECIPE.md.

### 3.10 How to test it
- Seebeck coefficient counts the surviving electrons whatever their mobility. Predicted −630 to −1010 µV/K for 1 % Ta made in air; ≈ −520 µV/K if every Ta electron survived.
- Conductivity vs temperature: activation energy ≈ 0.1 eV (hopping polarons). σ roughly doubles from 25 °C to 125 °C.
- Falsifiable: Ta-for-Ti made in air that is not ≥ 1000× more conductive than the pristine control would disprove the compensation model.

## 4. Conclusion
Ta⁵⁺ replacing Ti⁴⁺ is the only screened dopant whose extra electron goes to the TiNb2O7 host. That electron is a mobile small polaron:
Ta does not hold it (binding < 10 meV), and the trap depth and hop barrier are unchanged. Missing-Ti defects formed during synthesis eat part of
these electrons. The remainder still makes Ta-doped TNO 10³–10⁶ times more conductive than pristine TNO made the same way in air or argon,
which is enough to remove the electronic bottleneck for lithium uptake. The prediction is robust to every uncertain input we varied and agrees with
three independent experiments (Griffith 2019 and Voskanyan 2022 for electron mobility at known electron count; Dong 2025 for Ta raising the conductivity). Design rules: (1) replace Ti, not Nb; (2) 1–2 % Ta is enough;
(3) calcine in argon (or another inert gas) rather than air: the missing-Ti defects form during the long high-temperature step, and fewer form without oxygen.

## 5. Limits
- DFT+U values depend on U (checked for Ta: unchanged at 5.2 eV), small k-mesh (2×1×2), one supercell size (90 atoms).
- Hop barrier is a linear-path upper bound, and DFT+U overestimates barriers vs hybrid functionals: the mobility is on the low side.
- Mobility formula: 1/6 geometric factor and isotropic average (factor ~3). Covered by the sensitivity analysis.
- Compensation cell has 4 Ta per 9 Ti (heavy doping); defects treated as ideal and dilute; corrections (polaron, O2) shown with and without.
- One ordered Ti/Nb arrangement represents the disordered real material.
- O-vacancy energy: three sites screened unrelaxed, the lowest is being relaxed **[PENDING]**. Isolated vacancies are the right picture for small
  O loss (air, Ar); large O loss in Wadsley–Roth oxides is taken up by crystallographic shear, which our model does not include (affects only the strong-H2 case).
- Ti-vacancy content assumed in equilibrium at the anneal temperature; cation diffusion estimates say it is set during the high-temperature calcination.
- Not measured by us in a lab; SYNTHESIS_RECIPE.md gives the test.

## References
- Griffith et al., J. Am. Chem. Soc. 141, 16706 (2019): ionic and electronic conduction in TiNb2O7; Li0.25TiNb2O7 conductivity; DFT+U polaron 0.101 eV.
- Voskanyan et al., Chem. Mater. (2022), "Vacancy control in TiNb2O7": H2-reduced TNO 13.3 S/cm; TGA in Ar.
- Cui et al., Rare Metals 42, 3364 (2023): W0.06Ti0.91Nb2O7 1.1e-5 S/cm vs 1e-9 S/cm pure (side note only; see 3.6).
- Dong et al., Rare Metals 44, 9822 (2025), doi 10.1007/s12598-025-03559-6: Ta-doped TNO, improved conductivity, 85 % retention after 1500 cycles at 10C.
- Reuter & Scheffler, Phys. Rev. B 65, 035406 (2001): oxygen chemical potential.
- Wang, Maxisch, Ceder, Phys. Rev. B 73, 195107 (2006): O2 overbinding correction.
- US 9,806,338 B2 (UT-Battelle): Ta-substituted Ti–Nb oxides, single phase.
- Shannon, Acta Cryst. A 32, 751 (1976): ionic radii.
