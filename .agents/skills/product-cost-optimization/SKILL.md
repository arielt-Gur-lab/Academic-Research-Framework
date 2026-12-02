---
name: product-cost-optimization
description: "Estimate and reduce biotechnology product material and manufacturing costs with explicit scale, currency, yield and performance tradeoffs; distinguish bill of materials from price and total development cost."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# product-cost-optimization

## Required inputs

Architecture/BOM, costing unit (kit, device, batch, dose, test or another declared unit), usage per unit, procurement scale, pack sizes, dated quotations or documented estimates, currency/date and target scope: materials, finished goods, selling price or development budget.

## Method

1. Derive the BOM from the actual architecture: biological active materials/reagents, carriers or substrates, physical parts, consumables, controls, storage barriers and packaging. For an assay this may include collection devices, reporters and membranes; omit irrelevant categories rather than assuming every product is a test cartridge. Keep unknown prices unknown and distinguish optional from required components.
2. Convert package price and usable quantity into cost per declared product unit, with minimum order, expiry/waste, overfill and process yield assumptions. Do not substitute cost per test for cost per kit. Prevent double counting waste or yield already included in a finished component price.
3. Report material BOM separately from assembly, QC/release testing, failed units, shipping, tooling amortization, overhead, development and taxes. Compare the user's materials target to the matching subtotal; disclose other cost categories without redefining the target.
4. Record currency, exchange-rate source/date when conversion is used, purchasing scale and quote date. A paper's reported dollar cost is an attributed historical estimate, not a current local quote or a shekel target pass.
5. Model low/central/high estimates and volume/yield sensitivity. Optimize high-contribution components while carrying changes in sensitivity, invalid rate, stability, manufacturability and user actions back to their acceptance gates.

## Expected outputs

Traceable BOM table; scoped subtotals; scale and uncertainty scenarios; cost drivers; proposed changes with performance tradeoffs and unresolved vendor data.

## Content audience

Choose machine, human, or separate outputs for both from the task's actual consumer.
For tools and agent handoffs, preserve typed domain data, exact IDs, evidence status,
provenance and limitations under the receiving schema; no prose wrappers or HTML requirement.
For a person, provide the requested readable deliverable, explaining findings and uncertainty.
When both are needed, derive the presentation from the machine records and link its sources;
do not replace canonical records with a polished summary. Existing native formats stay native.
Read `references/content-audiences.md` for routing, workflow schemas and migration rules.
The reporting guidance below applies only when a human presentation is needed.

## Verification and tools

Use available spreadsheet or local calculation tools, retaining source prices, equations and units. Verify current prices/rates from authorized sources when needed; no purchase is implied. Use `interactive-scientific-reporting` for comparative tables and keep machine-readable costs.

## Failure and escalation

Do not claim the cost target is met if material items, scale or yield assumptions are missing. Reject optimizations that remove necessary controls without a replacement failure-detection strategy.

## Limitations

A BOM estimate is neither a supplier commitment nor commercial viability. Research-use pricing may not describe manufacturing costs; volume pricing may not apply to prototypes.

## Test cases

Positive: a $12 enzyme-kit BOM uses the requested per-kit denominator and exposes unknown packaging cost. Negative: a historical $7 assay cost is called under 20 ILS without matched scope or dated conversion; reject the claim. Currencies and ceilings come from the request, not these examples.

These scenarios define acceptance behavior, not executed product validation.
