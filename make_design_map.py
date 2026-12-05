# Design map (2026-12-05, Claude): predicted sigma of Ti(1-x)Ta(x)Nb2O7 vs anneal pO2 at 900 C, with the sensitivity band
# (same input ranges as sensitivity.py). Ti-vacancy-only mass action; O-vacancy electrons NOT included (pending vo.py) -> pristine shown as measured references.
import itertools, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, comp_analysis as C
T = 1173; lp = np.linspace(-26, 0, 105)
POLS = (0.0, 4*0.101, 4*0.116, 4*0.135); O2CS = (0.0, 1.36); MUS = (1.6e-3/3, 1.6e-3, 4.8e-3); DS = (-0.5, 0.0, 0.5)
fig, ax = plt.subplots(figsize=(6.2, 4.2))
for x, col in ((0.01, "#9bb8d3"), (0.05, "#2f6ea5"), (0.10, "#14365c")):
    lo, med, hi = [], [], []
    for l in lp:
        m = C.mu(T, 10.0**l)
        s = [C.surviving(C.dE0 + p - o + d - 2*m, x=x, T=T) * x * 7.32e21 * 1.602e-19 * mu for p, o, mu, d in itertools.product(POLS, O2CS, MUS, DS)]
        lo.append(min(s)); med.append(np.median(s)); hi.append(max(s))
    if x == 0.05: ax.fill_between(lp, lo, hi, color=col, alpha=0.2, lw=0, label="x = 0.05: range over all uncertain inputs")
    ax.plot(lp, med, color=col, lw=2, label=f"Ta x = {x:.2f} (median)")
ax.axhline(1e-9, color="#b5452f", ls="--", lw=1.0); ax.text(-25.5, 1.6e-9, "pristine, air-made, measured (~1e-9 S/cm)", color="#b5452f", fontsize=8)
# pristine from the combined defect model (O vacancies refill on cooling to 900 K), with the computed E_VO (vo_analysis.best_EVO), both corrections
try:
    import vo_analysis as V, defect_model as M
    ev = V.best_EVO()
    if ev:
        E_raw, site, final = ev; band = []
        for a_ti, a_vo in ((C.POL, -2 * 0.116), (C.POL - C.O2C, -2 * 0.116 + 0.68)):
            Tq = V.calibrate_Tq(E_raw + a_vo, C.dE0 + a_ti)   # O-vacancy quench T fixed by measured air-made pristine (1e-9 S/cm)
            band.append([M.sigma(M.solve2(0.0, T, Tq, 10.0**l, C.dE0 + a_ti, E_raw + a_vo)[0]) for l in lp])
        lo, hi = np.minimum(*band), np.maximum(*band)
        ax.fill_between(lp, lo, hi, color="#eb6834", alpha=0.3, lw=0)
        ax.plot(lp, np.sqrt(lo * hi), color="#eb6834", lw=2, label="pristine (model, O vacancies, calibrated to air value" + ("" if final else "; E_VO prelim.") + ")")
except Exception as e: print("pristine line skipped:", e)
for lab, p in (("air", 0.21), ("Ar", 1e-5), ("5% H2", C.p_H2(T))):
    ax.axvline(np.log10(p), color="0.6", lw=0.8, ls=":"); ax.text(np.log10(p) + 0.2, 2e-10, lab, fontsize=8, color="0.35")
ax.set_yscale("log"); ax.set_ylim(1e-10, 2); ax.set_xlabel("log10 pO2 during 900 °C anneal (atm)"); ax.set_ylabel("predicted σ at 298 K (S/cm)")
ax.set_title("Ta-doped TiNb2O7: electrons kept vs anneal atmosphere", fontsize=10); ax.legend(frameon=False, fontsize=7.5, loc="center left")
fig.tight_layout(); fig.savefig("figures/fig_design_map.png", dpi=200); print("saved figures/fig_design_map.png")
