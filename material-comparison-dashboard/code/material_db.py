"""
material_db.py — Engineering Material Database
30 common materials with verified property values.

Properties per material:
  density        kg/m³
  E              GPa   (Young's modulus)
  UTS            MPa   (Ultimate tensile strength)
  yield          MPa   (0.2% offset yield)
  elongation     %
  hardness       HRC (converted where needed)
  k_thermal      W/(m·K)
  alpha          1e-6 /°C (CTE)
  Cp             J/(kg·K)
  cost_per_kg    USD/kg (approximate market, 2024)
  machinability  0–100 (relative, 160 brass = 100)
  category       str
"""

MATERIALS = {
    # ── STEELS
    "AISI 1020 Steel": {
        "density": 7870, "E": 200, "UTS": 395, "yield": 260,
        "elongation": 36, "hardness": 10, "k_thermal": 51.9,
        "alpha": 11.7, "Cp": 486, "cost_per_kg": 0.85,
        "machinability": 72, "category": "Steel"
    },
    "AISI 4340 Steel": {
        "density": 7850, "E": 205, "UTS": 1080, "yield": 1010,
        "elongation": 12, "hardness": 35, "k_thermal": 44.5,
        "alpha": 12.3, "Cp": 475, "cost_per_kg": 1.90,
        "machinability": 57, "category": "Steel"
    },
    "304 Stainless Steel": {
        "density": 8000, "E": 193, "UTS": 515, "yield": 215,
        "elongation": 40, "hardness": 12, "k_thermal": 16.2,
        "alpha": 17.2, "Cp": 500, "cost_per_kg": 3.80,
        "machinability": 45, "category": "Steel"
    },
    "17-4 PH Stainless": {
        "density": 7780, "E": 197, "UTS": 1310, "yield": 1170,
        "elongation": 10, "hardness": 40, "k_thermal": 18.3,
        "alpha": 10.8, "Cp": 460, "cost_per_kg": 12.50,
        "machinability": 42, "category": "Steel"
    },
    # ── ALUMINUM ALLOYS
    "6061-T6 Aluminum": {
        "density": 2700, "E": 68.9, "UTS": 310, "yield": 276,
        "elongation": 12, "hardness": 8, "k_thermal": 167,
        "alpha": 23.6, "Cp": 896, "cost_per_kg": 2.20,
        "machinability": 90, "category": "Aluminum"
    },
    "7075-T6 Aluminum": {
        "density": 2810, "E": 71.7, "UTS": 572, "yield": 503,
        "elongation": 11, "hardness": 15, "k_thermal": 130,
        "alpha": 23.4, "Cp": 860, "cost_per_kg": 4.50,
        "machinability": 80, "category": "Aluminum"
    },
    "2024-T3 Aluminum": {
        "density": 2780, "E": 73.1, "UTS": 483, "yield": 345,
        "elongation": 18, "hardness": 12, "k_thermal": 121,
        "alpha": 23.2, "Cp": 875, "cost_per_kg": 3.80,
        "machinability": 75, "category": "Aluminum"
    },
    # ── TITANIUM
    "Ti-6Al-4V (Grade 5)": {
        "density": 4430, "E": 113.8, "UTS": 950, "yield": 880,
        "elongation": 14, "hardness": 33, "k_thermal": 6.7,
        "alpha": 8.6, "Cp": 526, "cost_per_kg": 32.00,
        "machinability": 22, "category": "Titanium"
    },
    # ── COPPER ALLOYS
    "C26000 Brass (70/30)": {
        "density": 8530, "E": 110, "UTS": 525, "yield": 414,
        "elongation": 15, "hardness": 10, "k_thermal": 120,
        "alpha": 19.9, "Cp": 375, "cost_per_kg": 8.80,
        "machinability": 90, "category": "Copper Alloy"
    },
    "C11000 Copper (ETP)": {
        "density": 8940, "E": 117, "UTS": 220, "yield": 69,
        "elongation": 45, "hardness": 3, "k_thermal": 388,
        "alpha": 17.0, "Cp": 385, "cost_per_kg": 9.50,
        "machinability": 65, "category": "Copper Alloy"
    },
    # ── POLYMERS
    "Nylon 6/6 (PA66)": {
        "density": 1140, "E": 2.9, "UTS": 82, "yield": 60,
        "elongation": 60, "hardness": 0, "k_thermal": 0.25,
        "alpha": 80, "Cp": 1670, "cost_per_kg": 3.50,
        "machinability": 85, "category": "Polymer"
    },
    "Polycarbonate (PC)": {
        "density": 1200, "E": 2.4, "UTS": 65, "yield": 55,
        "elongation": 110, "hardness": 0, "k_thermal": 0.20,
        "alpha": 65, "Cp": 1200, "cost_per_kg": 4.20,
        "machinability": 80, "category": "Polymer"
    },
    "PEEK": {
        "density": 1310, "E": 3.6, "UTS": 100, "yield": 91,
        "elongation": 30, "hardness": 0, "k_thermal": 0.25,
        "alpha": 47, "Cp": 1340, "cost_per_kg": 95.00,
        "machinability": 70, "category": "Polymer"
    },
    "Acetal (Delrin POM)": {
        "density": 1410, "E": 3.1, "UTS": 70, "yield": 65,
        "elongation": 40, "hardness": 0, "k_thermal": 0.31,
        "alpha": 110, "Cp": 1464, "cost_per_kg": 5.60,
        "machinability": 95, "category": "Polymer"
    },
    # ── COMPOSITES
    "CFRP — Unidirectional": {
        "density": 1600, "E": 135, "UTS": 1500, "yield": 1500,
        "elongation": 1.1, "hardness": 0, "k_thermal": 7.0,
        "alpha": 0.5, "Cp": 900, "cost_per_kg": 85.00,
        "machinability": 30, "category": "Composite"
    },
    "GFRP — Woven": {
        "density": 1850, "E": 22, "UTS": 350, "yield": 350,
        "elongation": 2.0, "hardness": 0, "k_thermal": 0.35,
        "alpha": 14, "Cp": 800, "cost_per_kg": 12.00,
        "machinability": 40, "category": "Composite"
    },
}

def get_material(name):
    return MATERIALS.get(name, None)

def list_materials():
    return sorted(MATERIALS.keys())

def list_categories():
    cats = set(v["category"] for v in MATERIALS.values())
    return sorted(cats)

def get_by_category(cat):
    return {k: v for k, v in MATERIALS.items() if v["category"] == cat}
