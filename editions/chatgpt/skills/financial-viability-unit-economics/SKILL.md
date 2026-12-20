---
name: financial-viability-unit-economics
description: "Evaluates startup and small-business unit economics, contribution margin, break-even volume, reverse revenue targets, CAC vs. CPL, LTV, payback period, working capital, cash runway, and 12/24/36-month scenario math with strict unit consistency."
---

# Financial Viability & Unit Economics

Applies rigorous unit-explicit financial validation so commercial flaws and unit-conversion traps never hide behind top-line GMV or optimistic mental math.

## 1. Calculation & Verification Protocol

- **Native Computation:** Whenever ChatGPT's Python / Code Interpreter / Data Analysis tool is available and material arithmetic, multi-step unit economics, or multi-month forecasts are required, **execute calculations in Python** rather than relying on mental arithmetic.
- **Tool-Unavailable Disclosure:** If code execution is unavailable in the current session, explicitly state that figures were verified algebraically and show the step-by-step arithmetic inline; refuse unsupported financial projections when critical base inputs are missing.

For comprehensive financial work apply `references/financial-model-audit-and-stress-tests.md` and reconcile the model before presenting it. Use the same audited model in projections, final deliverables and calculators.

## 2. Non-Negotiable Financial Rules

Load `references/financial-formulas-and-units.md` and `references/worked-financial-examples.md` for full formulas and regression checks:
1. **Strict Terminology Separation:** Never conflate **GMV** (gross marketplace volume), **Net Revenue** (commission/take-rate), **Gross Profit** (revenue minus COGS), **Contribution Margin** (gross profit minus variable fulfillment/transaction/API/compliance/marketing-variable costs), **Cash Flow**, **Contracted MRR/ARR** (`customers × monthly recurring fee`), and **Annualized Variable Revenue** (`monthly variable × 12` — NEVER call variable fees ARR).
2. **Time-Unit Consistency:** Never divide a `per_month` fixed cost directly by a `per_hour` or `per_transaction` contribution margin without explicitly multiplying by `expected_hours_per_month` or `transactions_per_month`.
3. **CPL ≠ CAC:** Always separate Cost Per Lead (`Marketing Spend / Leads`) from Customer Acquisition Cost (`Marketing + Sales Spend / Paying Customers = CPL / Conversion Rate`).
4. **LTV Uses Contribution Profit, Never Revenue:** `LTV = Monthly Contribution Margin × (1 / Monthly Churn Rate)` capped conservatively for early startups. Flag `LTV:CAC < 1.0` as value-destroying and payback `> 12 months` as cash-intensive.
5. **Feasibility Floors:** Reject impossible reverse targets immediately (e.g., aiming for `$5/hr` net contribution out of `$1.50/hr` gross commission revenue). Stress-test labor/service marketplaces at **50–70% realistic utilization**, never 100%.

## Reference Files
- `references/financial-formulas-and-units.md` — Exact formulas across revenue, token/API cost, unit economics, break-even, working capital, and runway.
- `references/worked-financial-examples.md` — Verified numerical benchmark calculations checking token pricing, marketplace take rates, CPL vs CAC, and supply capacity.
- `references/three-scenario-projections-guide.md` — Conservative / Base / Optimistic driver rules for 12-, 24-, and 36-month models.
