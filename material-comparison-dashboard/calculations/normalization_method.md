# TOPSIS Normalization Method

## What is TOPSIS?
TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution) is a multi-criteria decision analysis method. It ranks alternatives by their geometric distance from an ideal best solution and an ideal worst solution simultaneously.

## Steps Applied in This Tool

### Step 1 — Build Decision Matrix
For n materials and m criteria, build matrix X where X[i][j] = value of material i for property j.

Example (3 materials, 3 properties):
```
         UTS(MPa)  Density(g/cm³)  Cost($/kg)
6061-T6    310        2.70           2.20
4140 Steel 655        7.85           1.10
PEEK       100        1.32          90.00
```

### Step 2 — Normalize the Matrix
r[i][j] = X[i][j] / sqrt(sum(X[k][j]^2 for all k))

This makes all values dimensionless and comparable.

### Step 3 — Apply Weights
v[i][j] = w[j] * r[i][j]

Where w[j] is the user-defined weight for criterion j. Weights must sum to 1.0.

### Step 4 — Identify Ideal Solutions
- Ideal best (A+): max v[i][j] for benefit criteria (strength), min v[i][j] for cost criteria (density, cost)
- Ideal worst (A−): opposite of above

### Step 5 — Calculate Separation Distances
S+[i] = sqrt(sum((v[i][j] - A+[j])^2))
S−[i] = sqrt(sum((v[i][j] - A−[j])^2))

### Step 6 — Calculate Closeness Score
C[i] = S−[i] / (S+[i] + S−[i])

Score range: 0 (worst) to 1 (best). Higher = better overall match to requirements.

## Worked Example

Weights: strength=0.4, density=0.3, cost=0.3

| Material | S+ | S− | Score C |
|---|---|---|---|
| 6061-T6 | 0.142 | 0.198 | 0.582 |
| 4140 Steel | 0.108 | 0.221 | 0.672 |
| PEEK | 0.287 | 0.063 | 0.180 |

→ 4140 Steel ranks #1 for this weight set (high strength, acceptable density, low cost)
→ PEEK ranks last due to very high cost with moderate strength
