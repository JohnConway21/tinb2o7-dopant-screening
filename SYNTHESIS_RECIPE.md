> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Suggested lab test of the prediction: Ti(1−x)Ta(x)Nb2O7 vs pristine TiNb2O7

Written 2026-12-05 by Claude as delegated researcher, from the DFT results in RESULTS.md. This is the experiment that would test the prediction.
It is not something we did.

## What the calculations predict
- Ta must replace **Ti**, not Nb. Ta-for-Nb has the same charge (5+ for 5+) and adds no electrons. Ta-for-Ti (5+ for 4+) adds one electron per Ta.
- In air- or Ar-made material, missing-Ti defects eat part of those electrons. What is left still gives ~1e-4 to 1e-2 S/cm, against ~1e-9 S/cm for pristine made the same way.
- Compensation means more Ta gives only a little more conductivity, while every 1 % of Ta costs about 0.8 % capacity. **Best choice: x = 0.01–0.02.**
- An inert (Ar) final anneal keeps more of the Ta electrons than air. Pristine stays insulating there. This is the condition with the largest Ta advantage.

## Batch (10 g product, solid-state route, standard for TNO)
| x | TiO2 (g) | Nb2O5 (g) | Ta2O5 (g) |
|---|---|---|---|
| 0 (control) | 2.3104 | 7.6896 | 0 |
| 0.01 | 2.2786 | 7.6601 | 0.0637 |
| 0.02 | 2.2469 | 7.6308 | 0.1269 |
| 0.05 | 2.1535 | 7.5443 | 0.3136 |

The precursors carry 0.5x O per formula unit more than the product (Ta2O5 brings 2.5 O per Ta, TiO2 2 O per Ti). The surplus has to leave as O2.
That loss is exactly where the donor electrons come from, so the final anneal must not be strongly oxidizing.

## Steps
1. Dry the oxides (TiO2 anatase or rutile, Nb2O5, Ta2O5, ≥99.9 %) at 200 °C for 2 h, then weigh them.
2. Ball-mill in ethanol for 6–12 h (ZrO2 media). Dry, then press into pellets.
3. Calcine at 1200–1350 °C for 12–24 h (TNO literature: 1000–1350 °C; Griffith 2019 used 1350 °C for 96 h). Hotter keeps more Ta electrons: at 1 % Ta, 24–100 % survive in air at 1200 °C, 65–100 % at 1350 °C.
   **Cool in Ar or cool fast**: slow cooling in air through 900–1000 °C can add missing-Ti defects near particle surfaces.
   Cooling model (cooling.py): with ~1 µm particles the defects freeze at ~1150–1300 °C, so even air cooling keeps 20–100 % of the Ta electrons. With nanoparticles (~0.2 µm) they freeze near 1000 °C. Cool those in Ar. Regrind and repeat once. Check the XRD: it should be single-phase TNO (C2/m) with no Nb2O5, TiO2 or Ta2O5 peaks.
   *Kinetics note (RESULTS 2026-12-05 11:33): the missing-Ti defects are set during this long high-temperature step. A later short anneal at 900 °C only
   reaches the outer ~0.3 µm of each particle. For the strongest effect, do step 3 in flowing Ar (variant 3b) rather than in air.*
4. **Split each batch into two halves for the fair comparison** (plus, if possible, a third: step 3 done entirely in Ar):
   - (a) As made in air: cool in air.
   - (b) Final anneal in flowing Ar (or N2) at 900 °C for 4 h, then cool in Ar.
5. Measure on dense pellets (≥90 % density, sputtered Au contacts): 4-probe DC conductivity at 25 °C, plus the colour (pristine is white; electron-doped TNO is blue/grey).
6. Battery test: half-cells vs Li, 1.0–3.0 V. Rate test C/5 → 20C, compared with the pristine control made the same way. Use **the same carbon content** for every sample.

## The prediction, as a table to fill in
| Sample | Predicted σ (S/cm) | Measured σ |
|---|---|---|
| Pristine, air | ~1e-9 | |
| Pristine, Ar 900 °C | ~1e-9 – 1e-7 (pending O-vacancy run) | |
| x = 0.01, air | ~6e-6 – 4e-2 (median 6e-4) | |
| x = 0.02, Ar 900 °C | ~1e-4 – 6e-2 | |
| x = 0.05, air | ~9e-6 – 9e-2 (median 1e-3) | |

Also measure (fingerprints.py):
- **Seebeck coefficient**: it counts the electrons that survive, whatever their mobility. Predicted for Ta 1 % made in air: −630 to −1010 µV/K. Ta 1 % in Ar: −520 to −800 µV/K.
  If all Ta electrons survived it would be ≈ −520 µV/K (1 %) or −375 µV/K (5 %). A negative sign means electrons.
- **σ vs temperature** (200–400 K): Ta-doped should show an activation energy ≈ 0.1 eV (σ roughly doubles from 25 °C to 125 °C), the signature of hopping polarons.

Falsification: if Ta-for-Ti samples made in air are not at least ~1000× more conductive than the pristine control, the compensation model is wrong.
