# PMF, Technical Diligence & Operations Checklist

## Feature vs Standalone Business Test
Ask four questions:
1. Can an existing incumbent (Google, Microsoft, Shopify, Salesforce, ATS/ERP) ship this as a checkbox feature without changing its business model?
2. Does adoption require migrating messy daily workflow data out of a trusted system of record?
3. What happens on Day 31 if the customer solves their immediate one-time problem?
4. Would a rational buyer approve a separate vendor, contract, and procurement review for this single function?

## Technical & Compliance Failure Checkpoints
- **AI / ML Products:** Hallucination & edge-case cost (who pays when a 5% error triggers legal liability or customer refunds?), context window/API latency, third-party LLM Terms of Service or rate-limit risk.
- **Hardware / Physical Inventions:** Tooling/injection mold capex (`$15k–$100k+`), factory MOQs, drop-shipping breakage/returns, food-contact/safety testing (FDA, USDA, CPSC, CE, FCC).
- **Regulated Domains (Health, Fintech, Labor):** HIPAA, PCI-DSS, KYC/AML, sponsor-bank underwriting, worker misclassification risk.

## Concierge / Manual MVP Standard
Before writing production software or ordering 5,000 units:
- Deliver the promised outcome manually using spreadsheets, Loom, Zapier/airtable, or small-batch hand assembly for **3–5 paying pilot customers** to prove economic value first.
