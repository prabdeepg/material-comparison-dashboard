"""
Material Comparison Dashboard
Prabdeep Singh Ghatora | github.com/prabdeepg

Usage:
  python material_dashboard.py                          # compare default set
  python material_dashboard.py --list                  # list all materials
  python material_dashboard.py --compare "6061-T6,4140 Steel,PEEK"
  python material_dashboard.py --export results/comparison.csv
"""
import sys
import math

try:
    from material_database import MATERIALS
except ImportError:
    import os; sys.path.insert(0, os.path.dirname(__file__))
    from material_database import MATERIALS

PROPS = [
    ("uts_mpa",           "UTS (MPa)",       True),
    ("yield_mpa",         "Yield (MPa)",     True),
    ("density_gcc",       "Density g/cc",    False),
    ("elastic_gpa",       "E (GPa)",         True),
    ("thermal_cond_wpmk", "k (W/m·K)",       True),
    ("machinability_index","Machinability",  True),
    ("cost_usd_kg",       "Cost ($/kg)",     False),
]


def specific_strength(mat):
    d = MATERIALS[mat]
    return round(d["uts_mpa"] / d["density_gcc"], 1)


def print_table(names):
    col_w = max(len(n) for n in names) + 2
    print()
    header = f"{'Material':<{col_w}}" + "".join(f"{p[1]:>14}" for p in PROPS) + f"{'Spec.Str':>12}"
    print(header)
    print("─" * len(header))
    for name in names:
        d = MATERIALS[name]
        row = f"{name:<{col_w}}"
        for key, _, _ in PROPS:
            row += f"{d[key]:>14.2f}"
        row += f"{specific_strength(name):>12.1f}"
        print(row)
    print()


def topsis_rank(names, weights=None):
    keys = [p[0] for p in PROPS]
    benefit = [p[2] for p in PROPS]
    if weights is None:
        weights = [1/len(keys)] * len(keys)
    matrix = [[MATERIALS[n][k] for k in keys] for n in names]
    n_mat, n_crit = len(matrix), len(keys)
    col_norm = [math.sqrt(sum(matrix[i][j]**2 for i in range(n_mat))) for j in range(n_crit)]
    R = [[matrix[i][j]/col_norm[j] for j in range(n_crit)] for i in range(n_mat)]
    V = [[R[i][j]*weights[j] for j in range(n_crit)] for i in range(n_mat)]
    A_plus  = [max(V[i][j] for i in range(n_mat)) if benefit[j] else min(V[i][j] for i in range(n_mat)) for j in range(n_crit)]
    A_minus = [min(V[i][j] for i in range(n_mat)) if benefit[j] else max(V[i][j] for i in range(n_mat)) for j in range(n_crit)]
    S_plus  = [math.sqrt(sum((V[i][j]-A_plus[j])**2  for j in range(n_crit))) for i in range(n_mat)]
    S_minus = [math.sqrt(sum((V[i][j]-A_minus[j])**2 for j in range(n_crit))) for i in range(n_mat)]
    scores  = [S_minus[i]/(S_plus[i]+S_minus[i]) for i in range(n_mat)]
    ranked  = sorted(zip(names, scores), key=lambda x: -x[1])
    print("TOPSIS Ranking (equal weights across all 7 properties)")
    print("=" * 50)
    for rank, (name, score) in enumerate(ranked, 1):
        bar = "█" * int(score * 40)
        print(f"  #{rank}  {name:<22} {score:.3f}  {bar}")
    print()


def try_radar(names):
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        labels = [p[1] for p in PROPS]
        N = len(labels)
        angles = [n / float(N) * 2 * math.pi for n in range(N)]
        angles += angles[:1]
        fig, ax = plt.subplots(figsize=(8,8), subplot_kw=dict(polar=True))
        ax.set_facecolor("#0d1117")
        fig.patch.set_facecolor("#0d1117")
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(labels, color="white", size=9)
        ax.tick_params(colors="white")
        ax.spines["polar"].set_color("#30363d")
        ax.yaxis.set_tick_params(labelcolor="#8b949e")
        ax.set_ylim(0, 1)
        colors = ["#FF5C00","#3b82f6","#22c55e","#f59e0b","#a855f7","#ec4899"]
        maxes = {p[0]: max(MATERIALS[n][p[0]] for n in MATERIALS) for p in PROPS}
        for idx, name in enumerate(names[:6]):
            d = MATERIALS[name]
            values = [d[k]/maxes[k] for k,_,_ in PROPS]
            values += values[:1]
            color = colors[idx % len(colors)]
            ax.plot(angles, values, color=color, linewidth=2, label=name)
            ax.fill(angles, values, alpha=0.08, color=color)
        ax.legend(loc="upper right", bbox_to_anchor=(1.35,1.1),
                  labelcolor="white", facecolor="#161b22", edgecolor="#30363d")
        plt.title("Material Comparison Radar", color="white", size=14, pad=20)
        os.makedirs("results", exist_ok=True)
        plt.savefig("results/radar_comparison.png", dpi=150, bbox_inches="tight",
                    facecolor=fig.get_facecolor())
        print("Radar chart saved → results/radar_comparison.png")
        plt.close()
    except ImportError:
        print("(matplotlib not installed — skipping radar chart)")

import os

def main():
    if "--list" in sys.argv:
        print("\nAvailable materials:")
        for cat in ["Aluminum","Steel","Non-ferrous","Polymer","Composite"]:
            mats = [n for n,d in MATERIALS.items() if d["category"]==cat]
            print(f"  {cat}: {', '.join(mats)}")
        return

    default = ["6061-T6","7075-T6","4140 Steel","304 Stainless","ABS","CF Composite (UD)"]
    if "--compare" in sys.argv:
        idx = sys.argv.index("--compare")
        names = [n.strip() for n in sys.argv[idx+1].split(",")]
        missing = [n for n in names if n not in MATERIALS]
        if missing:
            print(f"Unknown materials: {missing}. Run --list to see options.")
            return
    else:
        names = default

    print_table(names)
    topsis_rank(names)
    try_radar(names)

if __name__ == "__main__":
    main()
