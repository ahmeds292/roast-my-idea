# Worked Financial Verification Examples

Use these audited reference calculations to check unit handling and catch subtle order-of-magnitude errors:

1. **AI Token Cost Precision:**
   - Inputs: `10,000` assessments/month × `2,000` tokens/assessment @ `$0.0004 per 1,000 tokens`.
   - Math: `Total Tokens = 20,000,000`. `(20,000,000 / 1,000) × $0.0004 = 20,000 × $0.0004 = $8.00/month` (`$0.0008/assessment`).
   - *Common Error Prevented:* Confusing per-1k vs per-token rates to claim `$8,000/month`.

2. **Contracted MRR vs Variable Commission Revenue:**
   - Inputs: `500` employers paying `$49/month` subscription PLUS `10%` commission on `$15/hour` worker wages (`$200` hrs/worker/mo optional).
   - Subscription MRR = `500 × $49 = $24,500/month` (`$294,000` contracted ARR).
   - Hourly Commission = `$15.00 × 10% = $1.50/hour` (annualized variable revenue, **not** contracted ARR).

3. **Compliance Cost & Net Contribution Margin:**
   - Inputs: `$60` per placement commission − `$30` background/compliance cost = `$30` net contribution per placement.
   - Impossibility check: Targeting `$5/hour` net contribution from `$1.50/hour` gross commission is mathematically impossible without raising take rate or hourly wage base.

4. **Reverse Break-Even & Required Supply Count:**
   - Inputs: Target `$25,500/month` variable revenue from `$1.50/hour` commission; each active worker logs `240` max / `~168` realistic billable hours/month (70% utilization).
   - Required Billable Hours = `$25,500 / $1.50 = 17,000 hours/month`.
   - At `240` hours/worker -> `ceil(17,000 / 240) = 71` active workers (at `168` realistic hours -> `ceil(17,000 / 168) = 102` active workers). At `33,333` required hours -> `ceil(33,333 / 240) = 139` workers.

5. **Ratio & Percentage Precision:**
   - `46 conversions / 10,000 visitors = 0.0046 = 0.46%` (never round or drop a zero to `4.6%`).

6. **CPL vs CAC Distinction:**
   - If Cost Per Lead (`CPL`) = `$12` and lead-to-paid conversion = `10%`, actual `CAC = $12 / 0.10 = $120` (10x higher than CPL).

7. **Supply Capacity vs Realized Revenue:**
   - `500` registered workers × `240` theoretical hours = `120,000` theoretical capacity hours/month — never treat 100% theoretical capacity as assured revenue without demand liquidity proof.
