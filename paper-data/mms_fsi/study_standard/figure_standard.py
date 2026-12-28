#!/usr/bin/env python3
"""Convergence figure of the manufactured FSI solution, standard settings.

  figure_standard.py <results_dir> <out.pdf>

(a) space: L2 errors at t = 0.4 with the temporal error extrapolated out;
(b) time: differences of successive solutions on n = 128. The Aitken and
Robin-Neumann results coincide at this scale; Robin-Neumann is plotted. Dotted: velocity
and pressure with the full time-derivative correction.
"""
import csv, sys
from pathlib import Path
here = Path(__file__).resolve()
sys.path.insert(0, str(next(p / "figstyle" for p in here.parents if (p / "figstyle").exists())))
import figstyle  # noqa: E402
figstyle.use()
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

R, OUT = Path(sys.argv[1]), sys.argv[2]
se = list(csv.DictReader(open(R / "sextrap.csv")))
td = list(csv.DictReader(open(R / "tdiff.csv")))
c = figstyle.OKABE_ITO
Q = {"U": (r"$\mathbf{v}_F$", c[0], "o"), "p": (r"$p_F$", c[1], "s"), "D": (r"$\mathbf{D}_S$", c[2], "^"),
     "Us": (r"$\dot{\mathbf{D}}_S$", c[3], "v"), "intTrac": (r"$\mathbf{t}^\Gamma$", c[4], "D")}


def slope(ax, x0, y0, w=2.0):
    x1, y1 = x0 * w, y0 * w ** 2
    ax.plot([x0, x1, x1, x0], [y0, y1, y0, y0], color="0.4", lw=0.6)
    ax.text(x1 * 1.05, (y0 * y1) ** 0.5, "2", fontsize=7, color="0.3", va="center")


fig, (a, b) = plt.subplots(1, 2, figsize=(figstyle.TEXTWIDTH, 0.45 * figstyle.TEXTWIDTH))
for q, (lab, col, mk) in Q.items():
    p = sorted((int(r["n"]), float(r["L2_extrap"])) for r in se if r["label"] == "V-R" and r["quantity"] == q)
    a.loglog([2 / n for n, _ in p], [v for _, v in p], marker=mk, ms=3, color=col, label=lab)
    for lb, ls in (("V-R", "-"), ("G-R", ":")):
        if lb == "G-R" and q not in ("U", "p"):
            continue
        p = sorted((float(r["dt_fine"]), float(r["diff_L2"])) for r in td if r["label"] == lb and r["quantity"] == q)
        b.loglog([x for x, _ in p], [v for _, v in p], ls=ls, marker=mk, ms=3, color=col, mfc=col if ls == "-" else "white")
slope(a, 2 / 128, 6e-6); slope(b, 4e-3, 6e-6)
a.set(xlabel="$h$", ylabel="L2 error"); b.set(xlabel=r"$\Delta t$", ylabel=r"$\|e_{2\Delta t}-e_{\Delta t}\|_2$")
figstyle.panel_label(a, "(a)"); figstyle.panel_label(b, "(b)")
a.legend(loc="lower right", ncol=2, fontsize=7)
b.legend(handles=[Line2D([], [], color="0.3", ls="-", marker="o", ms=3, label="standard"),
                  Line2D([], [], color="0.3", ls=":", marker="o", mfc="white", ms=3, label="full time-derivative correction")],
         loc="upper left", fontsize=7)
from matplotlib.ticker import NullFormatter  # noqa: E402
a.xaxis.set_minor_formatter(NullFormatter())
a.set_xticks([2 / n for n in (128, 64, 32, 16)], ["1/64", "1/32", "1/16", "1/8"])
b.set_ylim(top=0.15)
fig.tight_layout(w_pad=1.0)
fig.savefig(OUT)
