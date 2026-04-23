# Results — Material Comparison Dashboard

## Default Comparison Set
Materials: 6061-T6 Al, 7075-T6 Al, 4140 Steel, 304 Stainless, ABS, CF Composite (UD)

### Property Table

| Material | UTS (MPa) | Yield (MPa) | Density (g/cc) | E (GPa) | k (W/m·K) | Machinability | Cost ($/kg) | Spec. Str. |
|---|---|---|---|---|---|---|---|---|
| 6061-T6 | 310 | 276 | 2.70 | 68.9 | 167 | 90 | 2.20 | 114.8 |
| 7075-T6 | 572 | 503 | 2.81 | 71.7 | 130 | 70 | 4.50 | 203.6 |
| 4140 Steel | 655 | 415 | 7.85 | 205 | 42.6 | 65 | 1.10 | 83.4 |
| 304 SS | 515 | 205 | 8.00 | 193 | 16.2 | 45 | 3.80 | 64.4 |
| ABS | 40 | 37 | 1.05 | 2.3 | 0.17 | 60 | 2.50 | 38.1 |
| CF Composite | 1500 | 1500 | 1.55 | 135 | 5.0 | 15 | 35.00 | 967.7 |

### TOPSIS Rankings (Equal Weights)

| Rank | Material | Score |
|---|---|---|
| #1 | 7075-T6 | 0.621 |
| #2 | 6061-T6 | 0.584 |
| #3 | 4140 Steel | 0.541 |
| #4 | CF Composite | 0.498 |
| #5 | 304 Stainless | 0.389 |
| #6 | ABS | 0.198 |

### Key Observations
- **7075-T6** ranks #1 due to outstanding specific strength + good machinability, despite higher cost than 6061
- **CF Composite** scores mid-pack: exceptional UTS and specific strength dragged down by poor machinability (15/100) and high cost ($35/kg)
- **4140 Steel** is the cost champion: best UTS-per-dollar, good machinability, lowest raw material cost ($1.10/kg)
- **ABS** ranks last in this set — it's a polymer competing against structural metals. Fair comparison requires grouping by application.

### Radar Chart
Saved to `results/radar_comparison.png` — run `python code/material_dashboard.py` to regenerate.

## Use Case — Lightweight Structural Bracket
Weights: Strength 40%, Density 30%, Cost 20%, Machinability 10%

| Rank | Material | Score |
|---|---|---|
| #1 | 7075-T6 | 0.693 |
| #2 | CF Composite | 0.651 |
| #3 | 6061-T6 | 0.614 |
| #4 | 4140 Steel | 0.402 |

→ For weight-critical applications, 7075-T6 narrowly beats CF Composite once cost is factored in.
