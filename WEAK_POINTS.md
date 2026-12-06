> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Weak points and our answers

Written 2026-12-05 by Claude as delegated researcher. Every objection a careful expert could raise, the honest answer, and where the evidence is
(RESULTS.md entries by date).

### 1. "DFT+U just puts the electron wherever U tells it to. Isn't the polaron an artifact?"
- The same U (5.2 eV, ortho-atomic) on Ti and Nb gives a pristine polaron trap of 0.135 eV. An independent DFT+U study (Griffith 2019) gives 0.101 eV.
- The Ta result (electron leaves Ta, share 0.080–0.086) did not change when U(Ta) went from 3.1 to 5.2 eV, when the cutoff doubled, or with a different starting state.
- What matters for conductivity is mobility, and we checked it against two measurements at known electron count.
  We match Li0.25TiNb2O7 (Griffith 2019) and are ~100× below H2-reduced TNO (Voskanyan 2022), so our mobility estimate is conservative.

### 2. "Your hop barrier comes from a linear path, not a proper NEB."
- A linear path is an upper bound on the barrier. In a BiVO4 benchmark, linear path and NEB differed by ~4 %.
- DFT+U tends to overestimate hopping barriers compared with hybrid functionals. Both effects mean the true mobility is higher than ours.
- Pristine and Ta use the same method (0.112 vs 0.106 eV), so the comparison is unaffected.

### 3. "A 90-atom cell with 4 Ta in it is not 1–2 % doping."
- True. The compensation cell is heavily doped, so it gives the sign and an approximate size of the reaction energy, not an exact one.
- To cover this we added ±0.5 eV to the reaction energy in the sensitivity analysis. Every air-made case stays ≥ 6000× above pristine.
- The 4-Ta cell relaxed 1.43 eV below four single-Ta cells (Ta–Ta / band-filling effects). That makes compensation weaker, not stronger.

### 4. "Ti vacancies will eat all the Ta electrons, like in Nb-doped TiO2."
- That is the catch, and we computed it rather than ignoring it. In air, missing-Ti defects are favoured and take part of the electrons. The part that survives
  (0.3–8 % at 5 % Ta) still gives 1e-4–1e-2 S/cm.
- Experiment agrees: Ta-doped TNO is measured more conductive than pristine (Dong 2025). (Air-made W-doped TNO is also ~1e4× above pristine, Cui 2023, but that
  composition is charge-balanced by design and W traps its electrons in our screening, so we do not count it as support.)
- We assume equilibrium at 900 °C. Cation vacancies are slow to form, so real compensation is likely smaller: equilibrium is the worst case.

### 5. "Pristine TNO becomes conductive in H2 anyway (Voskanyan 2022). Why bother with Ta?"
- Yes, and we say so. After a strong H2 anneal the Ta advantage is small.
- Ta's value is in normal (air) or inert (Ar) processing. Pristine stays insulating there, and Ta-doped is 10³–10⁶× more conductive.
- Not tested by us (hypothesis): O-vacancy electrons can be lost if the powder is re-oxidized (e.g. heated in air later), whereas Ta's electrons are set by composition.

### 6. "Conductivity isn't capacity or rate. Does this matter for a battery?"
- Ta costs capacity (−0.8 % per 1 % Ta), so we computed the optimum: 1–2 % Ta.
- Ambipolar estimate: with Ta, electrons stop being the bottleneck for lithium uptake, even in the worst case. Li⁺ motion then sets the rate:
  1.5–230× faster initial uptake, not a million times. Claimed honestly.
- Dong 2025 measured better fast-charge cycling for Ta-doped TNO (85 % after 1500 cycles at 10C).

### 7. "Your corrections (polaron gain, O2 overbinding) are ad hoc."
- They are standard, stated before the results, and always shown with and without.
- The sensitivity analysis varies them over their full range: polaron gain 0–0.135 eV per electron, O2 correction 0 or 1.36 eV. The conclusion holds in every combination.

### 8. "The O-vacancy energy is one site, unrelaxed."
- Right now, yes: three sites are screened and the lowest is being relaxed. Relaxation lowers the energy.
- The air and Ar conclusion already holds for all four model variants with the unrelaxed value, and a lower E_VO makes pristine more conductive only under strong reduction.
  The H2 numbers are marked pending.

### 9. "Real TNO has Ti/Nb disorder; you used one ordered cell."
- The donor effect comes from stoichiometry (one Ta⁵⁺ for one Ti⁴⁺ → one electron), not from a particular site.
- The screening showed the electron goes to host Nb/Ti either way. Disorder would shift the energies by tenths of an eV, which the ±0.5 eV sensitivity covers.

### 10. "You didn't make anything in a lab."
- Correct. This is a computational prediction, with three independent experiments consistent with it.
- SYNTHESIS_RECIPE.md gives the exact test: masses, anneal, and a table of predicted values. If air-made Ta-for-Ti samples are not ≥ 1000× above the pristine control,
  the model is wrong.
