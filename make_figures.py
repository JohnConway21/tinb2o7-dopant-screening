# Report figures from computed numbers (RESULTS.md). Re-run after relax_comp_D finishes (compensation figure reads comp_analysis.py).
import sys, subprocess, re, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
C1, C2, C3 = "#2b6cb0", "#c05621", "#718096"

# 1 trap depth and hop barrier, pristine vs Ta on Ti
fig, ax = plt.subplots(figsize=(5, 3.4))
lab = ["Polaron trap depth", "Hop barrier"]; P = [0.135, 0.112]; T = [0.116, 0.106]
x = np.arange(2); ax.bar(x - 0.18, P, 0.36, color=C3, label="Pristine"); ax.bar(x + 0.18, T, 0.36, color=C1, label="Ta on Ti")
for i in range(2): ax.text(i - 0.18, P[i] + 0.003, f"{P[i]:.3f}", ha="center", fontsize=9); ax.text(i + 0.18, T[i] + 0.003, f"{T[i]:.3f}", ha="center", fontsize=9)
ax.set_xticks(x, lab); ax.set_ylabel("Energy (eV)"); ax.set_ylim(0, 0.17); ax.legend(frameon=False)
ax.set_title("Ta does not slow the electron (differences < 0.03 eV)", fontsize=10); fig.tight_layout(); fig.savefig("figures/fig_trap_hop.png", dpi=200)

# 2 conductivity vs Ta content, with measured Li0.25TiNb2O7 for the same electron count
fig, ax = plt.subplots(figsize=(5, 3.6))
mu = 1.6e-3; xs = np.logspace(-3, np.log10(0.3), 50); sig = xs * 7.32e21 * 1.602e-19 * mu
ax.loglog(xs, sig, color=C1, lw=2, label="Predicted, Ti$_{1-x}$Ta$_x$Nb$_2$O$_7$ (uncompensated)")
ax.fill_between(xs, sig / 3, sig * 3, color=C1, alpha=0.15, lw=0)
ax.axhline(1e-9, color=C3, ls="--"); ax.text(1.1e-3, 2e-9, "pristine TNO, measured", color=C3, fontsize=9)
ax.errorbar([0.25], [0.2], yerr=[[0.18], [1.8]], fmt="s", color=C2, capsize=3, label="Li$_{0.25}$TiNb$_2$O$_7$, measured (Griffith 2019)")
ax.set_xlabel("extra electrons per formula unit (= Ta content x)"); ax.set_ylabel("conductivity (S/cm)"); ax.set_ylim(1e-10, 10)
ax.legend(frameon=False, fontsize=8, loc="center right"); fig.tight_layout(); fig.savefig("figures/fig_sigma.png", dpi=200)

# 3 compensation energy vs oxygen chemical potential
out = subprocess.run([sys.executable, "comp_analysis.py"], capture_output=True, text=True).stdout
dE0 = float(re.search(r"dE\(dmu_O=0\): raw ([-+\d.]+)", out).group(1)); prelim = "PRELIMINARY" in out or "STILL RELAXING" in out
mu_ = np.linspace(-4.5, 0, 100); fig, ax = plt.subplots(figsize=(5.4, 3.6))
for add, lab, st in ((0.464, "with polaron correction", "-"), (0.464 - 1.36, "+ O$_2$ correction", "--")):
    ax.plot(mu_, dE0 + add - 2 * mu_, color=C1, ls=st, label=lab)
ax.axhline(0, color="k", lw=0.8)
for m, n in ((-1.40, "air 900°C"), (-1.90, "Ar 900°C"), (-3.84, "5% H$_2$ 900°C")):
    ax.axvline(m, color=C3, lw=0.8, ls=":"); ax.text(m + 0.05, 3.2, n, rotation=90, fontsize=8, color=C3, va="top")
ax.text(-4.4, -5.6, "Ti vacancies eat the electrons", fontsize=8); ax.text(-4.4, 2.6, "electrons survive", fontsize=8)
ax.set_xlabel("oxygen chemical potential Δμ$_O$ (eV)"); ax.set_ylabel("ΔE per Ti vacancy (eV)"); ax.set_ylim(-6, 4)
ax.set_title("Compensation" + (" (PRELIMINARY)" if prelim else ""), fontsize=10); ax.legend(frameon=False, fontsize=8, loc="lower right")
fig.tight_layout(); fig.savefig("figures/fig_compensation.png", dpi=200); print("ok", dE0, prelim)
