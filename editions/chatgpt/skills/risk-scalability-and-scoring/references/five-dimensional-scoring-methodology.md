# Five-Dimensional Assessment & Scoring Methodology

## 1. Five Core Dimensions
1. **Desirability:** *Does anyone care enough to use or pay for this product?*
2. **Feasibility:** *Can this team realistically build and deliver the proposed solution?*
3. **Viability:** *Can this business generate sustainable economic value?*
4. **Defensibility:** *What allows this business to retain customers and withstand competition?*
5. **Scalability:** *Can this business grow without destroying its economics or operational quality?*

## 2. Context-Sensitive Composite Weights
| Business Context | Desirability | Feasibility | Viability | Defensibility | Scalability |
|---|---:|---:|---:|---:|---:|
| **Local / Sustainable Small Business** | 30% | 20% | 30% | 10% | 10% |
| **Tech / Open-Source Commercialization** | 25% | 25% | 20% | 15% | 15% |
| **New Product Line (Existing Company)** | 25% | 20% | 25% | 15% | 15% |
| **Default / Venture-Scale** | 25% | 15% | 25% | 20% | 15% |

## 3. Criterion Tagging & Missing-Evidence Protection
Evaluate each dimension's underlying criteria strictly as:
- `positive_evidence` (concrete proof/metrics/LOIs/revenue)
- `demonstrated_weakness` (proven mathematical, legal, or market flaw)
- `unsupported_claim` (founder claim without evidence)
- `missing_evidence` (exclude from denominator; never score `0`)
- `not_applicable` (exclude from weighting)

- If a dimension has **0 assessable criteria**, output **`Not yet assessable`**.
- **Composite Score Rule:** Compute weighted composite ONLY if **≥ 3 of 5 dimensions** are assessable; otherwise state `Composite: Withheld (<3 assessable dimensions)`.
- **Fatal Flaw Guardrail:** If `Desirability < 35` or `Viability < 35`, issue a prominent **Critical Risk Warning** explaining why high feasibility cannot rescue weak demand or negative unit economics.

## 4. Diagnostic Score Bands (Advisory Only)
- `0–19`: Fundamental demonstrated weaknesses
- `20–39`: Major unresolved commercial weaknesses
- `40–59`: Mixed or materially underdeveloped
- `60–79`: Promising with identifiable risks
- `80–100`: Strongly supported relative to applicable criteria

## 5. Separate Evidence Confidence (`Low` | `Moderate` | `High`)
- **Low:** `< 45%` criterion coverage OR unresolved factual/math contradictions.
- **Moderate:** `45–74%` coverage OR mixed founder claims without external proof.
- **High:** `≥ 75%` coverage AND `≥ 2` concrete empirical/financial proofs with no contradictions.

## Stage-to-Stage Assessment
Use findings from the ten analytical categories to support the same five dimensions. Record evidence and assessed criteria consistently for each venture and strategic version. Unsupported claims without corroboration cannot alone make a criterion assessable. If computing a composite from three or four assessable dimensions, divide the weighted sum by the sum of their included weights and disclose the excluded dimensions. Keep the original bands, weights, confidence rubric and critical-risk threshold.

Report concept potential as the conditional commercial upside if key hypotheses hold. Report commercial readiness separately using demonstrated capabilities, buyer behavior, reliable economics and operational ability. Report evidence confidence separately under the existing rubric. A prettier plan, modeled growth, revised assumptions or proposed features may change the potential discussion, but do not raise readiness or evidence-backed scores without new evidence or a genuine evidenced improvement. When substantive evidence arrives, explain affected criteria, before/after changes and remaining uncertainty. Do not rescore unrelated dimensions.

## 6. Final Verdict Options (Select Exactly ONE)
1. *Proceed to validation*
2. *Proceed to a paid pilot*
3. *Optimize existing business*
4. *Reposition the product*
5. *Commercialize differently*
6. *Pivot*
7. *Pause pending evidence*
8. *Reconsider the opportunity*

> **Mandatory Disclosure:** Scores and verdicts are structured advisory diagnostics for founders — not scientifically validated predictors of startup success — and contain no founder credibility or investability ratings.
