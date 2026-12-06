> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# Tantalum Doping Makes the TiNb₂O₇ Battery Anode Electronically Conductive: A First-Principles Study Including the Synthesis Atmosphere

*Final report, prose version of REPORT_DRAFT.md. Every number is traced in RESULTS.md (the dated lab notebook). Passages marked [PENDING] wait for the relaxed oxygen-vacancy calculation, which affects only the strong-hydrogen case.*

## Abstract
TiNb₂O₇ (TNO) is a safe, fast-charging lithium-ion anode, but it is an electronic insulator (~10⁻⁹ S/cm). Using DFT+U calculations we looked for a substitutional dopant whose extra electron becomes a mobile carrier. Of four donors screened, only Ta⁵⁺ on a Ti⁴⁺ site gives its electron to the host. The electron forms a small polaron that Ta does not bind, with the same trap depth and hopping barrier as in pristine TNO. We then computed what limits doping in practice: titanium vacancies, which form during synthesis and each remove four electrons, and oxygen vacancies. A defect model built on these energies reproduces the measured insulating behaviour of pristine TNO made in air. It predicts that Ta-doped TNO made in air or argon is 10³–10⁶ times more conductive than pristine TNO made the same way. About 1–2 % Ta is optimal. We give a synthesis recipe and two measurements that would test the prediction.

## 1. Introduction
Fast-charging batteries need anodes that take up lithium quickly without forming lithium metal. TiNb₂O₇ does this well: it stores lithium at a safe voltage, has a high theoretical capacity (388 mAh/g), and its open crystal structure lets lithium ions move quickly. Its weakness is electrical. Both metal ions, Ti⁴⁺ and Nb⁵⁺, have empty d shells, so the pure material has no free electrons and conducts about as poorly as an insulator. Every lithium ion that enters needs an electron to arrive with it, so poor electronic conduction slows charging, most of all when the anode starts out empty.

Two fixes are common: coating particles with carbon, which helps only at the surface, or heating the material in hydrogen to remove oxygen, which makes it conductive but is a harsh and hard-to-control treatment. A substitutional dopant would put electrons inside every grain by composition alone. The question of this project: **which dopant, and will its electrons survive the way the material is actually made?**

## 2. Methods
All calculations used density functional theory with a Hubbard correction (PBE+U) in Quantum ESPRESSO 7.6, with PAW pseudopotentials (pslibrary 1.0.0) and plane-wave cutoffs of 60/240 Ry. U = 5.2 eV on Ti and Nb, 3.1 eV on Ta, with ortho-atomic projectors. Dopants were screened in a 30-atom cell. The main results use a 90-atom cell (Ti₉Nb₁₈O₆₃) with all atoms relaxed. To let an extra electron localize, calculations were spin-polarized and started from a small local distortion. Decision rules (pass/fail thresholds) were written down before each result was seen. METHODS.md lists every setting.

From these energies we derived three things:
- **Mobility**, from a small-polaron hopping model with the attempt frequency computed from our own polaron geometry.
- **Defect formation energies**, as a function of furnace temperature and oxygen pressure (oxygen chemical potential from NIST-JANAF data).
- **Free-electron concentration and conductivity**, from mass-action equilibrium with charge balance n = x + 2[V_O] − 4[V_Ti]. Here x is the Ta content, V_O are oxygen vacancies (each gives two electrons) and V_Ti are titanium vacancies (each takes four).

## 3. Results

### 3.1 Only tantalum releases its electron
We placed Ta, W, Mo or an extra Nb on a Ti site and asked how much of the dopant's extra electron stays on the dopant. The rule, fixed beforehand, was "pass below 0.25". Ta kept only 0.085 of its electron; W kept 0.54–0.73, extra Nb 0.66, and Mo 0.80. The Ta result did not change with a larger U on Ta, a doubled cutoff, or a different starting state. The physical reason: an electron settles in the lowest empty d level. Ta's 5d level lies above the host's Nb 4d band, so the electron leaves Ta. Mo⁶⁺ and W⁶⁺ carry a higher charge, which pulls their levels below the host band. An extra Nb has the host's own level plus a local positive charge, which traps the electron.

### 3.2 The freed electron moves freely
In the 90-atom cell the electron localizes on a niobium atom as a small polaron, with the surrounding oxygens pushed slightly outward. It costs 2–8 meV *more* to sit next to Ta than far from it, so Ta does not bind it. Its trap depth (0.115–0.117 eV) and hopping barrier (0.106 eV) match pristine TNO (0.135 and 0.112 eV) within our accuracy. The resulting mobility, 1.6 × 10⁻³ cm²/V·s at room temperature, reproduces the measured conductivity of Li₀.₂₅TiNb₂O₇, a material with a known number of added electrons. It lies about 100 times below hydrogen-reduced TNO, so our conductivity estimates are on the cautious side. Even with four Ta atoms in one cell, the Ta atoms hold no extra charge: their d occupation equals that of a Ta that has given its electron away.

### 3.3 The catch: synthesis creates defects that eat electrons
TNO is made by heating oxide powders in a furnace. A Ta-doped crystal can lower its energy by ejecting a titanium atom: four Ta electrons, one Ti atom and an O₂ molecule become a Ti vacancy and a unit of TiO₂. We computed this reaction with two fully relaxed 90-atom cells. It releases 5.3 eV at the oxygen-rich limit. How favourable it is depends on how much oxygen is in the furnace: it is favoured in air, weaker in argon, and reversed under hydrogen.

The effect is partial, not all-or-nothing, and it depends on when the defects freeze. Cation diffusion estimates show that Ti vacancies are set during the long high-temperature calcination and freeze as the powder cools. At 1 % Ta with micron-size grains, 20–100 % of the Ta electrons survive cooling in air, and nearly all survive cooling in argon. Very fine powders freeze at lower temperature and lose more electrons in air, so argon cooling matters most for them.

### 3.4 Fair comparison: the same synthesis with and without tantalum
Pristine TNO can also gain electrons by losing oxygen. We screened three oxygen sites. The easiest to remove sits between two titanium atoms: 5.1 eV at the oxygen-rich limit, before relaxation [PENDING: relaxed value]. Two versions of the defect model were tested against the measured conductivity of air-made pristine TNO.
- **Rejected:** freezing all defects at the anneal temperature predicts 10⁻⁵ S/cm, 10,000 times too high.
- **Kept:** letting oxygen vacancies refill as the powder cools gives a value close to the measurement.

With its one free setting fixed by that measurement (oxygen exchange stops at about 450–560 °C, a plausible value), the model gives:

| Made in | Pristine TNO | 1 % Ta | Ratio |
|---|---|---|---|
| Air, 900 °C | 10⁻⁹ S/cm (measured) | 2 × 10⁻⁴ – 5 × 10⁻³ S/cm | 2 × 10⁵ – 5 × 10⁶ |
| Argon, 900 °C | ~6 × 10⁻⁹ S/cm | 2 × 10⁻³ – 2 × 10⁻² S/cm | 3 × 10⁵ – 4 × 10⁶ |

Separately, we varied every uncertain input over its range: polaron energy gain, the O₂ binding correction, mobility (×3), ±0.5 eV on the reaction energy, and 1–10 % Ta. In the worst combination, air-made Ta-doped TNO is still about 6,000 times more conductive than pristine. We therefore quote **10³–10⁶ times** for air or argon synthesis.

Under a strong hydrogen anneal, pristine TNO itself becomes conductive (13 S/cm measured). Our isolated-vacancy model underestimates this, because large oxygen loss in this crystal family is accommodated by structural rearrangement (crystallographic shear), not by isolated vacancies. We therefore claim only that all Ta electrons survive under hydrogen, not a specific advantage.

### 3.5 How much tantalum, and what it buys
Each Ta adds weight and removes one titanium redox couple, costing about 0.8 % of theoretical capacity per 1 % Ta. Because compensation saturates the gain, ten times more Ta gives less than twice the conductivity, so **1–2 % Ta is the optimum**. For charging speed, lithium uptake needs Li⁺ and electrons to move together, and the slower of the two sets the pace. Pristine TNO is electron-limited at the start of lithiation. With Ta, even in the worst case, electrons outpace Li⁺, so the electron bottleneck disappears. The estimated speed-up of initial lithium uptake is 1.5–230 times, limited by Li⁺ diffusion. Ta acts like a small permanent "pre-lithiation" that stays even when the anode is fully emptied.

### 3.6 Can it be made, and how would we know?
Ta dissolves in TNO: a Ta-substituted titanium niobate is single-phase by X-ray diffraction (US Patent 9,806,338), and Ta⁵⁺ has the same ionic radius as Nb⁵⁺. The key detail is to replace *titanium*, not niobium. Ta in place of Nb has the same charge and adds no electrons, and that patent's Ta-for-Nb material performs much like plain TNO. A recipe with precursor masses is in SYNTHESIS_RECIPE.md: Ti₁₋ₓTaₓNb₂O₇, calcined at 1200–1350 °C, cooled in argon or quickly. Two measurements would test the mechanism directly:
- A **Seebeck coefficient** of about −600 to −1000 µV/K for 1 % Ta made in air counts the surviving electrons, independent of their mobility.
- An **activation energy** near 0.1 eV in conductivity versus temperature is the fingerprint of hopping polarons.

## 4. Discussion
The result rests on two separate findings. The first is chemical and robust: among the donors tested, only Ta puts its electron into the host, and the reason, the position of Ta's 5d level, is general. The second is about synthesis and was the main risk to the project. Donors in titanium oxides are often neutralized by cation vacancies; Nb-doped TiO₂, for example, conducts only when grown under reducing conditions. Computing that reaction directly showed that it removes part of the electrons, not all, and that furnace temperature, atmosphere and cooling control how many. This also explains why the literature reports a wide range of conductivities for modified TNO. Our predicted value for air-made Ta-doped TNO (~10⁻³ S/cm) falls at the level reported for vacuum-annealed and vanadium-doped TNO, below strongly hydrogen-reduced TNO. That makes it plausible, not extreme. A 2025 experimental study (Dong et al., Rare Metals) independently reports that Ta doping improves TNO's electrical conductivity.

## 5. Limitations
- DFT+U energies depend on U (checked for Ta), the k-point mesh (2×1×2) and the cell size (90 atoms).
- The hop barrier is an upper bound and DFT+U overestimates barriers, so the mobility is if anything too low.
- The compensation cell is heavily doped (4 Ta per 9 Ti), and defects are treated as ideal and dilute. A ±0.5 eV allowance covers this in the sensitivity analysis.
- One ordered Ti/Nb arrangement stands in for the disordered real material.
- Cation diffusion data come from a proxy (Nb in rutile).
- Anion donors such as fluorine were not screened.
- These are predictions; no samples were made.

## 6. Conclusion
Replacing 1–2 % of the titanium in TiNb₂O₇ with tantalum should turn the insulating anode into a conductor, 10³–10⁶ times better than the pristine material made the same way. The tantalum electron goes to the host and moves freely. Synthesis takes part of it away, but calcining hot and cooling without oxygen keeps most of it. Design rules: replace titanium, not niobium; use about 1–2 % Ta; calcine hot and cool in argon.

## References
1. K. J. Griffith et al., *J. Am. Chem. Soc.* **141**, 16706 (2019): ionic and electronic conduction in TiNb₂O₇.
2. A. A. Voskanyan et al., *Chem. Mater.* (2022): vacancy control in TiNb₂O₇.
3. F.-L. Dong et al., *Rare Metals* **44**, 9822 (2025), doi 10.1007/s12598-025-03559-6: Ta-doped TNO.
4. Cui et al., *Rare Metals* **42**, 3364 (2023): W-doped TNO (side note only).
5. K. Reuter and M. Scheffler, *Phys. Rev. B* **65**, 035406 (2001): oxygen chemical potential.
6. L. Wang, T. Maxisch, G. Ceder, *Phys. Rev. B* **73**, 195107 (2006): O₂ binding correction.
7. M. W. Chase, NIST-JANAF Thermochemical Tables (1998): O₂, H₂, H₂O data.
8. L. R. Sheppard et al., *J. Phys. Chem. B* (2007): Nb diffusion in rutile.
9. US Patent 9,806,338 B2 (UT-Battelle): Ta-substituted titanium niobium oxides.
10. R. D. Shannon, *Acta Cryst. A* **32**, 751 (1976): ionic radii.
11. Inada et al., *Int. J. Appl. Ceram. Technol.* (2019): vacuum-annealed TNO.
12. V⁵⁺-doped TiNb₂O₇, *Chem. Eng. J.* (2021), doi 10.1016/j.cej.2020.127190.
