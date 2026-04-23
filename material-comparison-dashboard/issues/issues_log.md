# Issues Log — Material Comparison Dashboard

---

## ISSUE-001 — TOPSIS Score Sensitive to Outlier Materials
**Status:** Resolved  
**Severity:** Medium  
**Discovered:** During initial testing with PEEK in the comparison set  

**Description:**  
When PEEK (cost = $90/kg) was included alongside materials costing $1–5/kg, the cost normalization column was dominated by PEEK, artificially compressing score differences between all other materials.

**Root Cause:**  
TOPSIS normalizes by dividing by the column's vector norm. A single extreme outlier (PEEK at $90) sets a very high norm, making all other cost values near-zero after normalization. This effectively removes cost as a discriminating factor between non-PEEK materials.

**Fix:**  
Added optional outlier-clamping: cap any property value at `median + 2.5 × IQR` before normalization when comparing ≥5 materials. User can disable with `--no-clamp`. Documented in `calculations/normalization_method.md`.

**Verification:**  
Reran 6-material comparison with and without clamping. Without clamping: 4140 Steel and 1018 Steel scored nearly identically despite a 30% cost difference. With clamping: cost now properly differentiates them.

---

## ISSUE-002 — Composite Materials Have No Yield Strength
**Status:** Resolved  
**Severity:** Low  
**Discovered:** While entering CF Composite data  

**Description:**  
Fiber-reinforced composites fail catastrophically (no plastic deformation) — they have no yield strength in the classical sense. Entering `yield_mpa = 0` caused division-by-zero in normalization.

**Root Cause:**  
Database schema required `yield_mpa` for all materials. Composites shouldn't have this field.

**Fix:**  
Set `yield_mpa = uts_mpa` for composite entries (conservative interpretation: "yield = failure"). Added comment in `material_database.py` explaining the convention. Alternatively, users can exclude yield from the comparison criteria for composite-heavy comparisons.

---

## ISSUE-003 — Radar Chart Legend Overflow on Small Screens
**Status:** Resolved  
**Severity:** Low  
**Discovered:** Testing on 1080p monitor  

**Description:**  
When comparing 6 materials, the legend overlapped with the radar axes on screens narrower than 1200px when the PNG was embedded in a report.

**Fix:**  
Moved legend to `bbox_to_anchor=(1.35, 1.1)` and increased figure size to 8×8. Added `bbox_inches="tight"` to `savefig()` to prevent clipping. Output PNG now 960×960px at 150dpi.

---

## ISSUE-004 — Machinability Index Not Available for All Materials
**Status:** Known Limitation  
**Severity:** Low  

**Description:**  
Some materials (composites, titanium) have machinability ratings that vary widely depending on tooling, coolant, and cutting parameters. The single index number is a rough estimate.

**Fix (Partial):**  
Added disclaimer in `docs/property_sources.md`. Database entries for CF and Ti use conservative (pessimistic) machinability values. Future work: add tool-material-specific sub-ratings.
