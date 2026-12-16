---
name: application-security-review
description: Use to assess defensive application controls and trust boundaries from code, design, or configuration.
---

# Application Security Review

## Required inputs

The authorized review scope, affected operations and assets, and available code and configuration.

## Execution steps

1. Scope the assets, actors, entry points, and trust boundaries that the change affects. Identify who should access sensitive data or perform privileged actions and where the restriction is enforced.
2. Inspect relevant controls such as server-side authorization, input handling, secrets, dependency integrity, or sensitive logging. For web applications, map findings to applicable OWASP ASVS requirements and record the edition used. Use NIST SSDF for development-process questions.
3. Record the observed gap, conditions, impact, and a defensive fix. Distinguish a source-level finding from an unverified assumption. Recommend checks that validate the expected control and report the scope of any checks performed. Reserve conformance claims for verified requirements within a defined scope.

Use [Service Boundary Security](../service-boundary-security/SKILL.md) when the finding needs operation-level authorization, tenant isolation, or browser-boundary checks.

### Review by trust boundary

Map each relevant operation from its entry point to authorization, data access, and side effects. Include background workers and callbacks when they act on the same protected assets. For changes to browser-facing paths, inspect credential handling and cache behavior at the same scope as the authorization decision.

| Evidence | Review question |
| --- | --- |
| Protected object lookup | Where are tenant, ownership, or resource permissions checked? |
| State change or integration | Which actor may trigger it, and can denied work reach persistence or a worker? |
| Error, log, or event | Which fields cross a boundary and which need filtering? |
| Dependency or trust change | What code or identity is newly trusted, and how is that trust constrained? |

## Expected output

Use one finding per control gap. Include path, affected operation, condition, impact, and defensive remedy. List any negative or isolation checks already run in safe fixtures. Label untested paths as open evidence and distinguish them from observed defects.

[OWASP ASVS](https://asvs.owasp.org/) · [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
