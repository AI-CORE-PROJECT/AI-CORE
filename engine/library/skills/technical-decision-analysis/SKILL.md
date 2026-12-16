---
name: technical-decision-analysis
description: Use to compare technical options against requirements, constraints, evidence, and decision trade-offs.
---

# Technical Decision Analysis

## Required inputs

The decision, alternatives, constraints, and criteria relevant to the user.

## Execution steps

1. Define the decision, alternatives, hard constraints, and criteria before evaluating the options. Use the same versions, workload, and time horizon across comparisons where possible.
2. Separate verified capabilities from assumptions. Explain unsupported or incomparable data. Account for operating cost, integration, and migration burden when they affect the decision.
3. Recommend the option that meets the constraints under stated assumptions when a recommendation is requested. Explain what would change the ranking and propose a focused pilot when uncertain criteria could reverse the decision. Use numerical weights only when there is a defensible basis for them.

Use [Source Verification](../source-verification/SKILL.md) when an external capability, policy, or support claim could change which option is viable.

### Comparison worksheet

For every option, record whether it meets each hard constraint, the strongest comparable evidence, and its main ongoing or migration cost. Use status such as **confirmed**, **unknown**, or **fails constraint** to avoid presenting a guess as a score. Keep the scope of any benchmark comparable across options.

### Worked comparison

When choosing a storage service with a hard region requirement and a soft latency target, first determine which options operate in the required region. Compare only feasible candidates against the same workload and account for migration, operational effort, and pricing assumptions. Say whether a load test could reverse the ranking.

## Expected output

State the decision criteria, compelling differences, and recommendation if requested. Explain what would change the recommendation and provide a focused way to validate the largest uncertainty.

[NASA guidance on decision analysis](https://www.nasa.gov/reference/6-8-decision-analysis/)
