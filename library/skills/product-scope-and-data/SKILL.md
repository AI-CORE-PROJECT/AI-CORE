---
name: product-scope-and-data
description: Use to define a user-approved MVP, meaningful usage metrics, and privacy-conscious data requirements.
---

# Product Scope and Data

## Required inputs

The product outcome, target users, current scope, and any known data requirements.

## Execution steps

1. Identify the user outcome, the smallest end-to-end flow that supports it, and measurable acceptance criteria. Separate must-have behavior from later work, and present scope and trade-offs for the user to decide.
2. Define usage measures that answer a product question. Specify the event, population, denominator where relevant, time window, and decision it informs. Use observed data when reporting results, and label missing baselines and targets.
3. Map each personal-data field to its purpose, access, retention, deletion, and recipients. Minimize default collection and avoid personal data in analytics when aggregate measurements are sufficient. Check applicable requirements and escalate unresolved legal questions to the responsible reviewer. Where GDPR applies, use Articles 5 and 25 as starting points for minimization and privacy by design.
4. Verify the selected flow with representative or synthetic data. Check event correctness and that configured access, retention, and deletion behavior match the approved requirements. Report unresolved compliance decisions without claiming blanket compliance.

### Decision worksheet

- **Outcome:** target users, current problem, smallest flow that resolves it, and measurable completion.
- **Scope:** must-have behavior, later work, unresolved choices, and constraints the user has approved.
- **Measurement:** event definition, population and denominator, time window, and decision the metric supports.
- **Data:** field or event, reason to collect it, access, retention, deletion, and recipients.

### Worked check

For an MVP booking flow, define success as a confirmed booking in the service, not a click on the submit button. Measure completion against the eligible starts using a defined time window, and keep personal information out of measurement when a pseudonymous or aggregated count is sufficient for the agreed decision. Verify event behavior with synthetic data before interpreting production results.

## Expected output

Report the scope decision and measurable success criteria. Call out assumptions about data processing and legal decisions owned by the appropriate reviewer.

[GOV.UK measuring success](https://www.gov.uk/service-manual/measuring-success) · [GDPR text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) · [EDPB privacy-by-design guidance](https://www.edpb.europa.eu/documents/guidelines/guidelines-42019-on-article-25-data-protection-by-design-and-by-default_en)
