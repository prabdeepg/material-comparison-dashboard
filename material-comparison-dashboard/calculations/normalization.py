"""
TOPSIS multi-criteria scoring for material comparison.
Standalone script — can be run independently.
"""
import numpy as np

def topsis(matrix, weights, benefit_criteria):
    """
    matrix: 2D list [n_materials x n_criteria]
    weights: list of floats summing to 1.0
    benefit_criteria: list of bool (True=higher is better, False=lower is better)
    Returns: list of closeness scores (0-1, higher=better)
    """
    X = np.array(matrix, dtype=float)
    n, m = X.shape
    assert len(weights) == m
    assert len(benefit_criteria) == m

    # Step 1: Normalize
    col_norms = np.sqrt((X**2).sum(axis=0))
    R = X / col_norms

    # Step 2: Weighted normalized matrix
    W = np.array(weights)
    V = R * W

    # Step 3: Ideal best / worst
    A_plus  = np.where(benefit_criteria, V.max(axis=0), V.min(axis=0))
    A_minus = np.where(benefit_criteria, V.min(axis=0), V.max(axis=0))

    # Step 4: Separation distances
    S_plus  = np.sqrt(((V - A_plus)**2).sum(axis=1))
    S_minus = np.sqrt(((V - A_minus)**2).sum(axis=1))

    # Step 5: Closeness
    C = S_minus / (S_plus + S_minus)
    return C.tolist()


if __name__ == "__main__":
    # Example: 6061-T6, 4140 Steel, PEEK
    # Properties: UTS(MPa), Density(g/cm3), Cost($/kg)
    matrix = [
        [310,  2.70,  2.20],   # 6061-T6
        [655,  7.85,  1.10],   # 4140 Steel
        [100,  1.32, 90.00],   # PEEK
    ]
    weights          = [0.40, 0.30, 0.30]
    benefit_criteria = [True, False, False]   # UTS: more=better; Density/Cost: less=better

    scores = topsis(matrix, weights, benefit_criteria)
    materials = ["6061-T6", "4140 Steel", "PEEK"]

    print("\nTOPSIS Scoring Results")
    print("=" * 35)
    for mat, score in sorted(zip(materials, scores), key=lambda x: -x[1]):
        bar = "█" * int(score * 30)
        print(f"{mat:<15} {score:.3f}  {bar}")
    print()
