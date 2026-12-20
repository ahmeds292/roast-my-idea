# Three-Scenario Financial Projection Rules (12 / 24 / 36 Months)

When a founder requests multi-month projections, build three explicitly separated columns/scenarios (via Gemini Python Code Execution when available, rendering clean CSV/Markdown tables or Gemini Canvas output; export to Google Sheets/Docs where supported):

## Scenario Multipliers Applied to Base Drivers
- **Conservative:** New customer acquisition `0.65×` base | Monthly churn `1.25×` base | CAC `1.25×` base.
- **Base:** Founder-stated or verified baseline assumptions (`1.0×`).
- **Optimistic:** New customer acquisition `1.35×` base | Monthly churn `0.85×` base | CAC `0.90×` base.

## Required Monthly Outputs
- Active Customers (start + new − churned)
- Monthly Revenue, Gross Profit, Variable/Acquisition Spend, Fixed OpEx, Net Operating Profit/Loss
- Ending Cash Balance (`Previous Cash + Net Operating Cash Flow − CapEx/Inventory`), highlighting **Lowest Cash Point (Peak Funding Need)** and **Break-Even Month** (first month with positive operating cash flow, or `Not reached within horizon`).

## Mandatory 4-Bucket Provenance Separation
Every financial report must open with:
1. **User-Provided Inputs**
2. **Hypothetical Assumptions** (explicitly flagged placeholders)
3. **Calculated Outputs**
4. **Unavailable Information** (gaps needed for investor-grade accuracy)
