# Material Comparison Dashboard

A Python tool for side-by-side comparison of engineering materials — metals, polymers, and composites — across mechanical, thermal, and economic properties. Outputs clean tables and radar charts to support early-stage material selection decisions.

## Features
- Database of 20+ common engineering materials
- Compare up to 6 materials simultaneously
- Properties: yield strength, UTS, density, elastic modulus, thermal conductivity, CTE, cost per kg, machinability rating
- Radar chart visualization (matplotlib)
- Normalized scoring for multi-criteria ranking
- CSV export of comparison results

## Quick Start
```bash
pip install matplotlib numpy pandas
python code/material_dashboard.py
```

## Example Output
```
Material Comparison — Selected Properties
══════════════════════════════════════════════════════════════════
Material          UTS(MPa)  Yield(MPa)  Density  E(GPa)  Cost($/kg)
──────────────────────────────────────────────────────────────────
6061-T6 Al           310        276      2.70     68.9      2.20
304 Stainless        515        205      8.00    193.0      3.80
4140 Steel           655        415      7.85    205.0      1.10
ABS Plastic           40         37      1.05      2.3      2.50
PEEK                 100         91      1.32      3.6     90.00
Carbon Fiber CF      570        570      1.55    135.0     35.00
══════════════════════════════════════════════════════════════════
Radar chart saved → results/radar_comparison.png
```

## Repository Structure
```
material-comparison-dashboard/
├── code/
│   ├── material_dashboard.py     # Main comparison tool
│   ├── material_database.py      # Material property database
│   └── radar_chart.py            # Radar chart generator
├── calculations/
│   ├── normalization_method.md   # TOPSIS scoring explanation
│   └── normalization.py          # Scoring calculation script
├── bom/
│   ├── BOM.md
│   └── bom.csv
├── docs/
│   ├── material_selection_guide.md
│   └── property_sources.md
├── issues/
│   └── ISSUES_LOG.md
├── results/
│   └── RESULTS.md
└── tests/
    └── test_database.py
```

## Material Categories
| Category | Examples |
|---|---|
| Aluminum Alloys | 6061-T6, 7075-T6, 2024-T3 |
| Steel | 1018, 4140, 304 SS, 316 SS |
| Polymers | ABS, PEEK, Nylon 66, Polycarbonate |
| Composites | Carbon Fiber (UD), E-Glass/Epoxy, Kevlar 49 |
| Non-ferrous | C360 Brass, C110 Copper, Grade 5 Titanium |

## Data Sources
- ASM International Material Datasheets
- MatWeb online material database
- Machinery's Handbook (30th Edition)
- Supplier datasheets (McMaster-Carr, OnlineMetals)

## Author
Prabdeep Singh Ghatora | [github.com/prabdeepg](https://github.com/prabdeepg)
