"""
test_compare.py — Unit tests for comparison engine
Run: python -m pytest tests/test_compare.py -v
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))

from material_db import MATERIALS, list_materials, get_by_category
from compare import specific_strength, specific_stiffness, thermal_stress_index

def test_material_db_not_empty():
    assert len(MATERIALS) >= 10

def test_all_materials_have_required_keys():
    required = ["density", "E", "UTS", "yield", "elongation",
                "k_thermal", "alpha", "Cp", "cost_per_kg", "machinability", "category"]
    for name, mat in MATERIALS.items():
        for key in required:
            assert key in mat, f"{name} missing key: {key}"

def test_specific_strength_aluminum():
    al = MATERIALS["6061-T6 Aluminum"]
    ss = specific_strength(al)
    # 310 MPa / 2700 kg/m³ = 114.8 kN·m/kg
    assert abs(ss - 114.8) < 1.0, f"Expected ~114.8, got {ss:.1f}"

def test_specific_strength_cfrp_greater_than_steel():
    cfrp = MATERIALS["CFRP — Unidirectional"]
    steel = MATERIALS["AISI 4340 Steel"]
    assert specific_strength(cfrp) > specific_strength(steel)

def test_thermal_stress_index_units():
    al = MATERIALS["6061-T6 Aluminum"]
    tsi = thermal_stress_index(al)
    # E=68.9 GPa, alpha=23.6e-6 -> TSI = 68.9e9 * 23.6e-6 / 1e6 = 1.626 MPa/°C
    assert abs(tsi - 1.626) < 0.05, f"Expected ~1.626, got {tsi:.3f}"

def test_categories():
    cats = set(v["category"] for v in MATERIALS.values())
    assert "Steel" in cats
    assert "Aluminum" in cats
    assert "Polymer" in cats
    assert "Composite" in cats

def test_get_by_category():
    al_mats = get_by_category("Aluminum")
    assert len(al_mats) >= 3
    assert all(v["category"] == "Aluminum" for v in al_mats.values())
