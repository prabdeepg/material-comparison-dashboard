# Abstract — Material Comparison Dashboard

## Problem Statement
Early-stage design decisions often hinge on material selection, yet comparing dozens of candidate materials across 8–10 properties simultaneously is tedious and error-prone when done manually in spreadsheets.

## Objective
Build a Python-based dashboard that consolidates a curated material database, enables multi-property side-by-side comparison, and produces a radar chart for visual decision support — reducing material selection time from hours to minutes.

## Methodology
- Assembled a database of 22 engineering materials across 4 categories
- Defined 9 comparison properties: UTS, yield strength, density, elastic modulus, thermal conductivity, CTE, machinability index, cost/kg, and specific strength
- Implemented TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution) normalized scoring for multi-criteria ranking
- Generated radar charts using matplotlib's polar axes with per-property normalization

## Key Results
- 22-material database covering metals, polymers, composites, and non-ferrous alloys
- Radar chart clearly distinguishes material trade-offs (e.g., CF composite: high strength-to-weight, poor machinability, high cost vs. 6061-T6: moderate strength, excellent machinability, low cost)
- TOPSIS scores ranked 6061-T6 as top general-purpose material for structural brackets when cost and machinability weighted equally with strength
- Tool reduced a typical 6-material comparison from ~45 minutes (manual spreadsheet) to under 2 minutes

## Conclusions
The dashboard is most valuable during concept-phase design reviews when the team is narrowing from 5–10 candidate materials to 2–3 finalists. The radar chart format communicates trade-offs to non-engineers (project managers, procurement) without requiring them to read tables of numbers.

## Skills Demonstrated
Python (pandas, matplotlib, numpy) · Material science fundamentals · Multi-criteria decision analysis · Data visualization · Engineering database design
