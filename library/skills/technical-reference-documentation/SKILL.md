---
name: technical-reference-documentation
description: Use to write reference entries for existing APIs, commands, configuration keys, and data formats.
---

# Technical Reference Documentation

## Required inputs

The supported interface, authoritative implementation, and requested versions or options.

## Execution steps

1. Identify the authoritative schema, implementation, or built-in help for the supported version. Label mismatches that need resolution before copying them into the reference.
2. Describe each applicable field, command, or option using a consistent structure. Include accepted values or types, required status, defaults, units, output, and relevant error conditions. Include version or platform restrictions only where verified.
3. Test a representative example against the contract or implementation when feasible. Link to task guides for procedures. Keep the reference consistent with generated specifications and update the underlying source when the reference is built from it.

### Reference entry template

Use the fields that apply: name, purpose, input or type, required status, defaults, supported values, version limits, output, error conditions, and an example. Prefer parallel formatting across entries and avoid introducing unsupported aliases or implied defaults.

### Worked check

For a CLI option, confirm the flag spelling, accepted values, and actual default against the parser or supported help. Exercise one valid use and one invalid value when safe. If an example is illustrative or only checked against source, label its status. For an API, keep required fields and example payloads consistent with the authoritative schema.

## Expected output

Point readers to the generated source or implementation where it owns the reference. Include conditions that change behavior and link to a procedure when using the feature requires a workflow.

[Diátaxis reference guidance](https://diataxis.fr/reference/) · [OpenAPI Specification for HTTP API descriptions](https://spec.openapis.org/oas/latest.html)
