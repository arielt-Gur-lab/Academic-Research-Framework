---
name: microfluidic-system-design
description: "Plan active or passive microfluidic transport, reagent sequencing and thermal interfaces in biological devices under explicit volume, timing, materials and operating constraints."
license: MIT
metadata:
  version: "0.3.0"
  priority: "P2"
  provenance: "original-arf"
---

# microfluidic-system-design

## Required inputs

User-action map; sample/reagent properties and volumes or ranges; assay timing/temperature requirements; channel architecture; containment, manufacturing, storage and power constraints.

## Method

1. Draw reservoirs, flow paths, splitting, mixing, valves, reaction zones, readout and waste. Account for delivered volume, dead volume, retained fluid, evaporation and input routed to controls; do not assume the entire input reaches every channel.
2. Identify drive and sequencing mechanisms appropriate to the requirements: capillarity, pumps, user pressure, preloaded release or passive timing. Powered actuation is acceptable when allowed. Examine relevant fluid viscosity, bubbles, input retention, wetting variation, clogging, orientation and incomplete activation; do not assume saliva or swabs.
3. Define interfaces between input preparation, reagent delivery/rehydration, reaction zones and the intended output or detection interface. Assess adsorption, fouling, carryover and wetted-material compatibility where relevant. A fluid-transport demonstration alone does not establish integrated biological function.
4. If thermal control is needed, compare permitted powered, passive or chemical heating/cooling. Map activation, warm-up, hold and cool-down to process requirements. Evaluate ambient range, gradients, volume, heat loss, containment and failure indication. Distinguish development instrumentation from equipment included in the final product; instrument-free operation is required only if the current brief says so.
5. Plan sealed operation, backflow prevention and waste containment, especially when amplification is present. List reagent-contact materials, storage barriers and compatibility evidence required before integration.
6. Define bench acceptance measures for volume balance, routing, timing, temperature profile, leakage and readout under intended-use variation. Keep unmeasured geometry/performance assumptions visible.

## Expected outputs

Fluidic/thermal schematic; volume and timing budgets; reagent/interface table; failure-mode map; testable subsystem acceptance criteria and missing physical data.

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

Use dimensional calculations or simulation only with available tools and stated material/geometry assumptions. Preserve model inputs and execution status. Use `product-cost-optimization` for fabrication tradeoffs and `interactive-scientific-reporting` for meaningful comparisons.

## Failure and escalation

Flag a candidate as unresolved when the selected active/passive sequencing, thermal profile, material compatibility or adequate delivery lacks support. For an amplified assay, do not claim sealed operation when its protocol requires opening after amplification.

## Limitations

A schematic or idealized calculation does not validate manufacturing yield, shelf life, heat safety or sample robustness. Internal chemical heating is a subsystem to verify, not an automatic solution to no electricity.

## Test cases

Positive: a pumped protein sensor evaluates adsorption, dead volume and timing with its allowed pump. Negative: a split-channel cartridge assigns the entire input to two independent channels simultaneously; reject the mass balance. A separate SNP example may evaluate per-allele delivery but is not the default.

These scenarios define acceptance behavior, not executed product validation.
