# Material Selection Guide

## Overview
This guide explains how to use the Material Comparison Dashboard for engineering design decisions.

## Step 1 — Define Requirements
Before comparing materials, list your design requirements in priority order:

| Requirement | Type | Priority |
|---|---|---|
| Yield strength ≥ 200 MPa | Hard constraint | Must-have |
| Density < 5 g/cm³ | Soft constraint | High |
| Machinability index ≥ 50 | Soft constraint | Medium |
| Cost/kg < $5 | Soft constraint | Medium |
| Operating temp up to 150°C | Hard constraint | Must-have |

## Step 2 — Filter by Hard Constraints
Run `material_dashboard.py --filter` to eliminate materials that fail hard constraints before scoring.

## Step 3 — Score Remaining Candidates
TOPSIS scoring normalizes each property between 0–1 and applies your weights:
```
python code/material_dashboard.py --compare "6061-T6,4140 Steel,PEEK,CF Composite" --weights "strength:0.3,density:0.2,cost:0.3,machinability:0.2"
```

## Step 4 — Interpret the Radar Chart
Each axis = one normalized property. Larger area = better overall performer for your weight set. Avoid materials with one extremely short axis (single-property failure).

## Common Use Cases

### Structural Bracket (Load-bearing, machined)
Best candidates: 6061-T6, 4140 Steel  
Key trade-off: Al = lighter + cheaper to machine; Steel = stronger + cheaper raw material

### Housing/Enclosure (Non-structural, injection molded)
Best candidates: ABS, Polycarbonate, Nylon 66  
Key trade-off: ABS = cheapest; PC = better impact; Nylon = better wear resistance

### High-Temperature Component (>150°C)
Best candidates: 304 SS, 4140 Steel, PEEK  
Key trade-off: Metals handle higher temps; PEEK is the only polymer option here

### Weight-Critical Aerospace Part
Best candidates: 7075-T6, Carbon Fiber, Grade 5 Ti  
Key trade-off: CF = best specific strength; Ti = best corrosion resistance; 7075 = cheapest of the three
