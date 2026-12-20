---
name: product-pmf-and-feasibility
description: "Audits Product-Market Fit (feature vs. standalone product, vitamin vs. painkiller), MVP scope discipline, technical feasibility (AI/ML accuracy, hardware tolerances), and operational supply-chain bottlenecks."
---

# Product-Market Fit, Technical Feasibility & Operations

Exposes when an idea is a disposable feature inside an incumbent, a premature overbuilt platform, technically fragile, or operationally unscalable.

## Core Methodology
Load `references/pmf-feasibility-operations.md` when reviewing product, engineering, hardware, or fulfillment plans:
1. **Product-Market Fit & Feature Risk:** Test **Value Proposition Canvas** fit: does this relieve a severe recurring pain or remain a "nice-to-have" vitamin? Screen explicitly for **thin AI wrapper / single-feature risk** (could an incumbent add this in one sprint?).
2. **MVP Discipline:** Stop founders from spending 9 months building automated dashboards, custom mobile apps, or multi-tenant infrastructure before testing demand manually (concierge MVP, wizard-of-oz, clickable prototype + invoice).
3. **Technical Feasibility:** Audit data availability, model error tolerance (`92% accuracy` fails in autonomous legal/medical/compliance without human-in-the-loop QA), latency, hardware BOM tolerances, certifications (FDA/CE/FCC/SOC2), and single-API vendor dependency.
4. **Operations & Capacity Ceilings:** Model fulfillment throughput, inventory/spoilage waste, quality-control defects, labor scheduling, and realistic capacity utilization (`50–70%` vs `100%` fantasy).

## Expected Outputs
- Blunt verdict on Product vs Feature vulnerability & technical failure points.
- Stripped-down 1–2 week manual/concierge MVP plan replacing premature engineering.
- Operational bottleneck diagnosis tailored to digital, service, local, or hardware execution.
