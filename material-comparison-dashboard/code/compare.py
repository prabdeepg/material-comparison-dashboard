"""
compare.py — Comparison engine and radar chart generator
"""
import math
import sys

try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    import numpy as np
    HAS_PLOT = True
except ImportError:
    HAS_PLOT = False

from material_db import MATERIALS

DISPLAY_PROPS = [
    ("UTS",             "UTS (MPa)",          True,  1.0),
    ("yield",           "Yield (MPa)",         True,  1.0),
    ("E",               "Modulus (GPa)",       True,  1.0),
    ("density",         "Density (kg/m³)",     False, 1.0),   # lower = better
    ("elongation",      "Elongation (%)",      True,  1.0),
    ("k_thermal",       "Conductivity W/mK",   True,  1.0),
    ("cost_per_kg",     "Cost ($/kg)",         False, 1.0),   # lower = better
    ("machinability",   "Machinability",       True,  1.0),
]

def specific_strength(mat):
    return (mat["UTS"] * 1e6) / mat["density"] / 1000   # kN·m/kg

def specific_stiffness(mat):
    return (mat["E"] * 1e9) / mat["density"] / 1e6     # MN·m/kg

def thermal_stress_index(mat):
    return mat["E"] * 1e9 * mat["alpha"] * 1e-6 / 1e6  # MPa/°C

def print_table(names):
    mats = {n: MATERIALS[n] for n in names if n in MATERIALS}
    if not mats:
        print("No valid materials found."); return

    col_w = max(len(n) for n in mats) + 2
    header = f"{'Property':<26}" + "".join(f"{n:>{col_w}}" for n in mats)
    print(header)
    print("─" * len(header))

    rows = [
        ("Density (kg/m³)",    [f"{m['density']:,.0f}"     for m in mats.values()]),
        ("Young's Modulus (GPa)", [f"{m['E']:.1f}"         for m in mats.values()]),
        ("UTS (MPa)",          [f"{m['UTS']:,.0f}"         for m in mats.values()]),
        ("Yield Strength (MPa)",[f"{m['yield']:,.0f}"      for m in mats.values()]),
        ("Elongation (%)",     [f"{m['elongation']:.1f}"   for m in mats.values()]),
        ("Thermal Cond. W/mK", [f"{m['k_thermal']:.1f}"   for m in mats.values()]),
        ("CTE (µm/m·°C)",      [f"{m['alpha']:.1f}"       for m in mats.values()]),
        ("Cost ($/kg)",        [f"${m['cost_per_kg']:.2f}" for m in mats.values()]),
        ("Machinability",      [f"{m['machinability']}"    for m in mats.values()]),
        ("", [""]*len(mats)),
        ("Spec. Strength kN·m/kg",[f"{specific_strength(m):.1f}" for m in mats.values()]),
        ("Spec. Stiffness MN·m/kg",[f"{specific_stiffness(m):.1f}" for m in mats.values()]),
        ("Thermal Stress MPa/°C",[f"{thermal_stress_index(m):.2f}" for m in mats.values()]),
    ]
    for label, vals in rows:
        if not label:
            print("─" * len(header)); continue
        row = f"{label:<26}" + "".join(f"{v:>{col_w}}" for v in vals)
        print(row)

def radar_chart(names, outfile="radar.png"):
    if not HAS_PLOT:
        print("matplotlib not installed — skipping chart"); return

    mats = {n: MATERIALS[n] for n in names if n in MATERIALS}
    props = [p for p in DISPLAY_PROPS]
    labels = [p[1] for p in props]
    N = len(props)

    # Normalize
    raw = {name: [m[p[0]] for p in props] for name, m in mats.items()}
    mins = [min(raw[n][i] for n in raw) for i in range(N)]
    maxs = [max(raw[n][i] for n in raw) for i in range(N)]

    def norm(val, mn, mx, higher_better):
        if mx == mn: return 0.5
        r = (val - mn) / (mx - mn)
        return r if higher_better else 1 - r

    normalized = {}
    for name, vals in raw.items():
        normalized[name] = [norm(vals[i], mins[i], maxs[i], props[i][2])
                            for i in range(N)]

    angles = [n / N * 2 * math.pi for n in range(N)]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#161b22")

    colors = ["#FF5C00", "#58a6ff", "#3fb950", "#f78166", "#d2a8ff",
              "#ffa657", "#79c0ff", "#56d364"]

    for idx, (name, vals) in enumerate(normalized.items()):
        v = vals + vals[:1]
        c = colors[idx % len(colors)]
        ax.plot(angles, v, color=c, linewidth=2, linestyle="solid")
        ax.fill(angles, v, color=c, alpha=0.15)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, size=9, color="#c9d1d9")
    ax.set_yticklabels([])
    ax.grid(color="#30363d", linewidth=0.8)
    ax.spines["polar"].set_color("#30363d")

    legend = [mpatches.Patch(color=colors[i % len(colors)], label=n)
              for i, n in enumerate(mats)]
    ax.legend(handles=legend, loc="upper right", bbox_to_anchor=(1.35, 1.15),
              facecolor="#161b22", edgecolor="#30363d", labelcolor="#c9d1d9", fontsize=9)

    plt.title("Material Comparison — Radar Chart", color="#e6edf3",
              fontsize=13, pad=20)
    plt.tight_layout()
    plt.savefig(outfile, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    print(f"Chart saved → {outfile}")
    plt.close()
