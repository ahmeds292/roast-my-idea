# Financial Formulas & Unit Consistency Reference

Verify units at every step (`per_hour`, `per_transaction`, `per_month`, `per_year`, `per_1k_tokens`, `per_1m_tokens`). Never combine figures with mismatched units.

## 1. AI & Token API Cost
- `Total Tokens = Assessments × Tokens_per_Assessment`
- `Total Cost = (Total Tokens / Rate_Divisor) × Price_per_Rate_Unit`
  - Where `Rate_Divisor = 1,000` for `per_1k_tokens` or `1,000,000` for `per_1m_tokens`.
- `Cost per Assessment = Total Cost / Assessments`

## 2. Revenue Definitions (Recurring vs Variable)
- **Contracted Subscription MRR / ARR:**
  - `MRR = Paying Customers × Monthly Price per Customer`
  - `Contracted ARR = MRR × 12` *(Only for contracted recurring subscriptions)*
- **Commission / Usage / Marketplace Take-Rate (Annualized Variable, NOT ARR):**
  - `Commission per Unit = Base Rate × (Commission % / 100)`
  - `Contribution per Unit = Commission per Unit − Direct Variable/Compliance Cost per Unit`
  - `Monthly GMV = Monthly Transactions × Average Order Value`
  - `Monthly Net Revenue = Monthly GMV × (Take Rate % / 100)`
  - `Annualized Variable Revenue = Monthly Net Revenue × 12`

## 3. Acquisition & Unit Economics
- **Cost Per Lead (CPL) vs Customer Acquisition Cost (CAC):**
  - `CPL = Marketing Spend / Total Leads`
  - `CAC = CPL / (Lead-to-Customer Conversion % / 100) = Total Acquisition Spend / Paying Customers`
- **Gross Profit & Contribution Margin:**
  - `Gross Margin % = ((Price − COGS) / Price) × 100`
  - `Contribution Margin per Customer Month = Price − COGS − Variable Onboarding/Support/API/Compliance/Payment Cost`
- **Customer Lifetime Value (LTV) & Payback:**
  - `Expected Lifetime (months) = 1 / Monthly Churn Decimal`
  - `LTV = Contribution Margin per Month × Expected Lifetime (months)`
  - `LTV:CAC Ratio = LTV / CAC`
  - `CAC Payback Months = CAC / Contribution Margin per Month` *(Undefined/Infinite if Contribution Margin ≤ 0)*

## 4. Break-Even & Reverse Revenue Targets
- **Unit-Safe Break-Even:**
  - `Break-Even Monthly Units = Fixed Monthly Costs / Contribution Margin per Monthly Unit`
  - For hourly contribution (`c_hr`): either compute `Break-Even Hours/Month = Fixed Monthly Costs / c_hr`, then divide by `Realistic Billable Hours per Active Worker per Month` (`Math.ceil`) to find **Required Active Workers**.
  - **Impossibility Guard:** If `Target Contribution Margin per Unit > Gross Revenue per Unit − Direct Variable Cost per Unit`, flag immediately as mathematically infeasible.

## 5. Working Capital, Capacity & Cash Runway
- **Cash Runway (Months):** `Current Cash / Net Monthly Burn` *(where `Net Burn = Monthly Cash Outflows − Monthly Cash Receipts`; profitable if Net Burn ≤ 0)*
- **Cash Conversion Cycle:** `DIO (Days Inventory) + DSO (Days Receivables) − DPO (Days Payables)`. High DSO + upfront MOQ causes "growth-induced cash crunch."
- **Capacity Utilization:** `Actual Billable Hours / Maximum Theoretical Capacity Hours`. Realistic steady-state for marketplaces/agencies: **50–70%**.
