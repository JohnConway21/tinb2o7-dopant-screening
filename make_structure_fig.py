# Structure figure: 90-atom TNO cell (relaxed pristine), projected along b. Marks Ta site (Ti1, Ta-on-Ti runs), polaron site (Nb9),
# nearest-neighbour test site (Nb5), Ti vacancy site (Ti2, compensation cell) and the Ta sites of the compensation cell.
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, pipeline_relaxed_ref as P
s = open("scf_pristine_neutral_sc.in").read(); cell = P.cell_of(s)
lab, f = P.final_positions("relax_pristine_neutral_sc"); X = (f % 1.0) @ cell
print(np.round(cell, 2))
ax_i, ax_j = 0, 2   # project on the a-c plane (b = long axis of the supercell? check printed cell)
col = {"O": "#e53e3e", "Ti": "#a0aec0", "Nb": "#3182ce"}; size = {"O": 18, "Ti": 70, "Nb": 70}
fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
for ax, (i, j, name) in zip(axs, ((0, 2, "a-c"), (0, 1, "a-b"))):
    for el in ("O", "Ti", "Nb"):
        m = [k for k, l in enumerate(lab) if l == el]; ax.scatter(X[m, i], X[m, j], s=size[el], c=col[el], edgecolors="k", linewidths=0.3, label=el, zorder=2)
    for k, txt, c in ((1, "Ta (Ta-on-Ti runs)", "#d69e2e"), (9, "polaron (Nb9)", "#38a169"), (5, "next to Ta (Nb5)", "#805ad5"), (2, "Ti vacancy", "k")):
        ax.scatter(X[k-1, i], X[k-1, j], s=260, facecolors="none", edgecolors=c, linewidths=2.2, zorder=3, label=txt)
    for k in (3, 33, 61, 63): ax.scatter(X[k-1, i], X[k-1, j], s=150, marker="s", facecolors="none", edgecolors="#d69e2e", linewidths=1.5, zorder=3)
    ax.set_aspect("equal"); ax.set_xlabel(f"{name[0]} (Å)"); ax.set_ylabel(f"{name[2]} (Å)"); ax.set_title(f"projection on {name}", fontsize=10)
h, l = axs[0].get_legend_handles_labels(); h.append(plt.Line2D([], [], marker="s", ls="", mfc="none", mec="#d69e2e")); l.append("Ta sites, compensation cell")
fig.legend(h, l, loc="lower center", ncol=4, frameon=False, fontsize=8); fig.tight_layout(rect=(0, 0.12, 1, 1)); fig.savefig("figures/fig_structure.png", dpi=200)
