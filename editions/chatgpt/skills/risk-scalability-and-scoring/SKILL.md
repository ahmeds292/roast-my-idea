---
name: risk-scalability-and-scoring
description: "Conducts 12-month business pre-mortems, marketplace liquidity/scalability audits, and the Five-Dimensional Assessment (Desirability, Feasibility, Viability, Defensibility, Scalability) with separate Evidence Confidence and Not-Yet-Assessable missing-evidence protection."
---

# Risk Assessment, Scalability & Five-Dimensional Scoring

Exposes second-order failure chains, marketplace scaling limits, and executes the non-arbitrary **Five-Dimensional Assessment** in the initial Roast, when relevant evidence changes, and for requested scorecards or a Final Verdict.

## 1. Risk & Scalability Methodology
Load `references/pre-mortem-and-scalability.md` for causal death-chain analysis:
- **12-Month Pre-Mortem:** Assume the business failed cleanly 12 months post-launch and trace the **3 sharpest causal chains** (demand stall, CAC/margin collapse, off-platform leakage, regulatory/TOS block, product liability, or working-capital crunch). Never write generic risks like "competition could increase."
- **Scalability Audit:** Test marginal economics (does customer `#1,000` get cheaper to serve than `#10`, or do human onboarding/support scale linearly?). For marketplaces, audit chicken-and-egg cold start, geographic liquidity fragmentation, and disintermediation.

## 2. Five-Dimensional Assessment (Shared Across All Four Stages)
Load `references/five-dimensional-scoring-methodology.md` for exact weights, bands, and rules:
- Assess **Desirability**, **Feasibility**, **Viability**, **Defensibility**, and **Scalability** on `0–100` (computed cleanly in Python when available from applicable criterion scores).
- **Missing Evidence ≠ Zero:** Any dimension without assessable evidence **MUST display `"Not yet assessable"`** — never default missing info to `0`.
- **Composite Guardrail:** Compute composite only when `≥ 3` dimensions are assessable; trigger an explicit **Critical Risk Warning** if Desirability `< 35` or Viability `< 35`.
- **Separate Evidence Confidence:** Report `Low` / `Moderate` / `High` confidence independently from performance score. Keep scores consistent across conversational modes, updating only when new evidence arrives.
- **Advisory Disclaimer:** Explicitly note scores are structured diagnostic heuristics, **not** scientifically validated predictions of commercial success, and emit NO founder/credibility/investability scores.

## Reference Files
- `references/five-dimensional-scoring-methodology.md` — Weights, scoring bands, confidence rubric, and verdict tiers.
- `references/pre-mortem-and-scalability.md` — Causal pre-mortem patterns and marketplace cold-start / leakage defenses.
