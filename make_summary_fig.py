# Summary figure (2026-12-05, Claude): (a) screening, (b) compensation vs atmosphere, (c) same-treatment conductivity. Values from RESULTS.md / scripts.
import itertools, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, comp_analysis as C
BLUE, ORANGE, GRAY, INK, MUTED = "#2a78d6", "#eb6834", "#b4b2a9", "#1f1e1d", "#6b6a64"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(1, 3, figsize=(12, 3.9), gridspec_kw={"width_ratios": [1, 1.25, 1.25]})
# (a) screening: share of extra spin on the dopant (30-atom cells)
d = [("Ta", 0.085, 0.080, 0.086), ("W", 0.635, 0.54, 0.73), ("Nb", 0.66, 0.66, 0.66), ("Mo", 0.80, 0.80, 0.80)]
for i, (n, v, lo, hi) in enumerate(d):
    ax[0].bar(i, v, width=0.6, color=BLUE if v < 0.25 else GRAY)
    if hi > lo: ax[0].errorbar(i, v, yerr=[[v - lo], [hi - v]], color=INK, lw=1, capsize=3)
    ax[0].text(i, hi + 0.03, f"{v:.2f}" if n != "W" else "0.54–0.73", ha="center", fontsize=8, color=INK)
ax[0].axhline(0.25, color=MUTED, ls="--", lw=1); ax[0].text(-0.4, 0.27, "pass rule (set beforehand): < 0.25", ha="left", fontsize=7.5, color=MUTED)
ax[0].set_xticks(range(4), [x[0] for x in d]); ax[0].set_ylim(0, 1); ax[0].set_ylabel("share of extra electron on dopant")
ax[0].set_title("a  Where does the dopant's electron go?", loc="left", fontsize=9.5, color=INK)
# (b) fraction of Ta electrons surviving vs dmu_O (x = 0.05, 900 C)
dm = np.linspace(-4.2, -1.2, 200)
f_pol = [C.surviving(C.dE0 + C.POL - 2 * m) for m in dm]; f_o2 = [C.surviving(C.dE0 + C.POL - C.O2C - 2 * m) for m in dm]
ax[1].fill_between(dm, f_o2, f_pol, color=BLUE, alpha=0.25, lw=0, label="range of corrections")
ax[1].plot(dm, f_pol, color=BLUE, lw=2, label="with polaron gain"); ax[1].plot(dm, f_o2, color=BLUE, lw=2, ls="--", label="+ O2 correction")
for lab, m in (("air", C.mu(1173, 0.21)), ("Ar", C.mu(1173, 1e-5)), ("5% H2", C.mu(1173, C.p_H2(1173)))):
    ax[1].axvline(m, color=GRAY, lw=1, ls=":"); ax[1].text(m, 2.6, lab, fontsize=8, color=MUTED, ha="center", va="bottom")
ax[1].set_yscale("log"); ax[1].set_ylim(1e-4, 2.5); ax[1].set_xlim(-4.2, -1.2)
ax[1].set_xlabel("oxygen chemical potential Δμ_O during 900 °C anneal (eV)\n← more reducing        more oxidizing →"); ax[1].set_ylabel("fraction of Ta electrons kept (5 % Ta)")
ax[1].set_title("b  Missing-Ti defects eat part of them", pad=14, loc="left", fontsize=9.5, color=INK); ax[1].legend(frameon=False, fontsize=7.5, loc="lower left")
# (c) same-treatment conductivity: pristine vs Ta (1 %, 5 %), air and Ar at 900 C. Ta: sensitivity range (min/median/max).
POLS = (0.0, 4*0.101, 4*0.116, 4*0.135); O2CS = (0.0, 1.36); MUS = (1.6e-3/3, 1.6e-3, 4.8e-3); DS = (-0.5, 0.0, 0.5)
def ta(x, p):
    m = C.mu(1173, p); s = [C.surviving(C.dE0 + a - o + dd - 2*m, x=x) * x * 7.32e21 * 1.602e-19 * mu for a, o, mu, dd in itertools.product(POLS, O2CS, MUS, DS)]
    return min(s), float(np.median(s)), max(s)
# pristine: calibrated two-temperature model (vo_analysis.calibrate_Tq) with the best computed O-vacancy energy; air fixed at the measured 1e-9 by construction
import vo_analysis as V, defect_model as M
def pristine(p):
    E_raw = V.best_EVO()[0]; vals = []
    for a_ti, a_vo in ((C.POL, -2*0.116), (C.POL - C.O2C, -2*0.116 + 0.68)):
        Tq = V.calibrate_Tq(E_raw + a_vo, C.dE0 + a_ti); vals.append(M.sigma(M.solve2(0.0, 1173, Tq, p, C.dE0 + a_ti, E_raw + a_vo)[0]))
    return min(vals), float(np.sqrt(min(vals) * max(vals))), max(vals)
groups = [("air, 900 °C", 0.21, pristine(0.21)), ("Ar, 900 °C", 1e-5, pristine(1e-5))]
for g, (gl, p, pr) in enumerate(groups):
    vals = [("pristine", pr, ORANGE), ("1 % Ta", ta(0.01, p), BLUE), ("5 % Ta", ta(0.05, p), "#1c5cab")]
    for k, (lab, (lo, med, hi), col) in enumerate(vals):
        xpos = g * 3.6 + k
        ax[2].bar(xpos, med, width=0.8, color=col, bottom=1e-11, label=lab if g == 0 else None)
        ax[2].errorbar(xpos, med, yerr=[[med - lo], [hi - med]], color=INK, lw=1, capsize=3)
ax[2].set_yscale("log"); ax[2].set_ylim(1e-11, 10); ax[2].set_xticks([1, 4.6], [g[0] for g in groups]); ax[2].set_ylabel("conductivity at 25 °C (S/cm)")
ax[2].set_title("c  Same synthesis, with and without Ta", loc="left", fontsize=9.5, color=INK); ax[2].legend(frameon=False, fontsize=7.5, loc="upper left", ncol=3, bbox_to_anchor=(0, 1.0))
fig.text(0.995, 0.01, "bars: median; whiskers: range over all uncertain inputs (Ta) / both corrections (pristine; model calibrated to the measured air value). O-vacancy energy: easiest site, relax pending.",
         ha="right", fontsize=7, color=MUTED)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("figures/fig_summary.png", dpi=220); print("saved figures/fig_summary.png")
