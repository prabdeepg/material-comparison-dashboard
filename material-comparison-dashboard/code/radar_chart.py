"""
Standalone radar chart generator.
Call generate_radar(material_names) from external scripts.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from material_database import MATERIALS

PROPS = ["uts_mpa","yield_mpa","density_gcc","elastic_gpa",
         "thermal_cond_wpmk","machinability_index","cost_usd_kg"]
LABELS = ["UTS","Yield","Density","E-Modulus","Thermal k","Machinability","Cost"]
# For density and cost: invert normalization (lower is better → normalize as 1 - x/max)
INVERT = [False, False, True, False, False, False, True]


def generate_radar(names, output_path="results/radar.png", title="Material Comparison"):
    try:
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError:
        print("matplotlib required: pip install matplotlib")
        return

    maxes = {p: max(MATERIALS[n][p] for n in MATERIALS) for p in PROPS}
    N = len(PROPS)
    angles = np.linspace(0, 2*math.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8,8), subplot_kw=dict(polar=True))
    ax.set_facecolor("#0d1117"); fig.patch.set_facecolor("#0d1117")
    ax.set_xticks(angles[:-1]); ax.set_xticklabels(LABELS, color="white", size=9)
    ax.set_ylim(0, 1); ax.spines["polar"].set_color("#30363d")
    colors = ["#FF5C00","#3b82f6","#22c55e","#f59e0b","#a855f7","#ec4899"]

    for idx, name in enumerate(names[:6]):
        d = MATERIALS[name]
        vals = []
        for i, p in enumerate(PROPS):
            v = d[p] / maxes[p]
            if INVERT[i]: v = 1 - v
            vals.append(v)
        vals += vals[:1]
        c = colors[idx % len(colors)]
        ax.plot(angles, vals, color=c, linewidth=2, label=name)
        ax.fill(angles, vals, alpha=0.08, color=c)

    ax.legend(loc="upper right", bbox_to_anchor=(1.35,1.1),
              labelcolor="white", facecolor="#161b22", edgecolor="#30363d")
    plt.title(title, color="white", size=14, pad=20)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Radar chart saved → {output_path}")


if __name__ == "__main__":
    generate_radar(["6061-T6","4140 Steel","PEEK","CF Composite (UD)","Grade 5 Ti"])
