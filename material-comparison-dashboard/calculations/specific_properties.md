# Derived Property Calculations

## Specific Strength

```
σ_specific = UTS / ρ

Units: MPa / (kg/m³) = MPa·m³/kg = 10³ N·m/kg = kN·m/kg

Example — 6061-T6 Aluminum:
  UTS = 310 MPa = 310 × 10⁶ Pa = 310 × 10⁶ N/m²
  ρ   = 2,700 kg/m³

  σ_specific = (310 × 10⁶ N/m²) / (2,700 kg/m³)
             = 114,815 N·m/kg
             = 114.8 kN·m/kg

Example — AISI 1020 Steel:
  UTS = 395 MPa
  ρ   = 7,870 kg/m³

  σ_specific = (395 × 10⁶) / 7,870
             = 50,191 N·m/kg
             = 50.2 kN·m/kg
```

## Specific Stiffness (Specific Modulus)

```
E_specific = E / ρ

Units: GPa / (kg/m³) = GPa·m³/kg = 10⁶ N·m/kg = MN·m/kg

Example — 6061-T6 Aluminum:
  E = 68.9 GPa = 68.9 × 10⁹ Pa
  ρ = 2,700 kg/m³

  E_specific = (68.9 × 10⁹) / 2,700
             = 25.5 × 10⁶ N·m/kg
             = 25.5 MN·m/kg

Example — CFRP (Unidirectional, fiber direction):
  E = 135 GPa
  ρ = 1,600 kg/m³

  E_specific = (135 × 10⁹) / 1,600
             = 84.4 × 10⁶ N·m/kg
             = 84.4 MN·m/kg
```

## Thermal Stress Index

```
Thermal stress generated per °C of temperature change in a constrained member:

  σ_thermal = E × α × ΔT

  Index (per °C): E × α

Example — 304 Stainless Steel:
  E = 193 GPa
  α = 17.2 × 10⁻⁶ /°C

  Index = 193 × 10⁹ × 17.2 × 10⁻⁶
        = 3.32 × 10⁶ Pa/°C
        = 3.32 MPa/°C

  → For a 100°C ΔT in a fully constrained beam:
    σ = 3.32 × 100 = 332 MPa  (near yield for 304 SS at 215 MPa — problematic)

Example — 6061-T6 Aluminum:
  E = 68.9 GPa
  α = 23.6 × 10⁻⁶ /°C

  Index = 68.9 × 10⁹ × 23.6 × 10⁻⁶
        = 1.63 MPa/°C
  → 100°C ΔT → 163 MPa  (well below yield of 276 MPa — acceptable)
```

## Radar Chart Normalization

Each property is normalized to [0, 1] across the selected material set:

```
x_norm = (x - x_min) / (x_max - x_min)

Properties where lower is better (density, cost, CTE) are inverted:
x_norm = 1 - (x - x_min) / (x_max - x_min)
```
