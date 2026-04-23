"""
Tests for material database integrity and TOPSIS scoring.
Run: python -m pytest tests/ -v
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))
from material_database import MATERIALS

REQUIRED_KEYS = [
    "category","uts_mpa","yield_mpa","density_gcc","elastic_gpa",
    "thermal_cond_wpmk","cte_ppm_k","machinability_index","cost_usd_kg"
]

def test_all_materials_have_required_keys():
    for name, data in MATERIALS.items():
        for key in REQUIRED_KEYS:
            assert key in data, f"{name} missing key: {key}"

def test_no_negative_values():
    for name, data in MATERIALS.items():
        for key in REQUIRED_KEYS[1:]:  # skip 'category'
            assert data[key] >= 0, f"{name}.{key} is negative"

def test_density_reasonable():
    for name, data in MATERIALS.items():
        assert 0.5 <= data["density_gcc"] <= 25, f"{name} density out of range"

def test_machinability_0_to_100():
    for name, data in MATERIALS.items():
        assert 0 <= data["machinability_index"] <= 100, f"{name} machinability out of range"

def test_specific_strength_positive():
    for name, data in MATERIALS.items():
        ss = data["uts_mpa"] / data["density_gcc"]
        assert ss > 0, f"{name} specific strength is non-positive"

def test_topsis_scores_between_0_and_1():
    names = ["6061-T6","4140 Steel","ABS"]
    keys = ["uts_mpa","density_gcc","cost_usd_kg"]
    benefit = [True, False, False]
    matrix = [[MATERIALS[n][k] for k in keys] for n in names]
    n_mat, n_crit = len(matrix), len(keys)
    weights = [1/n_crit] * n_crit
    col_norm = [math.sqrt(sum(matrix[i][j]**2 for i in range(n_mat))) for j in range(n_crit)]
    R = [[matrix[i][j]/col_norm[j] for j in range(n_crit)] for i in range(n_mat)]
    V = [[R[i][j]*weights[j] for j in range(n_crit)] for i in range(n_mat)]
    A_plus  = [max(V[i][j] for i in range(n_mat)) if benefit[j] else min(V[i][j] for i in range(n_mat)) for j in range(n_crit)]
    A_minus = [min(V[i][j] for i in range(n_mat)) if benefit[j] else max(V[i][j] for i in range(n_mat)) for j in range(n_crit)]
    S_plus  = [math.sqrt(sum((V[i][j]-A_plus[j])**2  for j in range(n_crit))) for i in range(n_mat)]
    S_minus = [math.sqrt(sum((V[i][j]-A_minus[j])**2 for j in range(n_crit))) for i in range(n_mat)]
    scores  = [S_minus[i]/(S_plus[i]+S_minus[i]) for i in range(n_mat)]
    for s in scores:
        assert 0.0 <= s <= 1.0, f"Score {s} out of range"

print("All tests defined. Run: python -m pytest tests/ -v")
