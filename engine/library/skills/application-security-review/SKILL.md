---
name: application-security-review
description: Use to assess defensive application controls and trust boundaries from code, design, or configuration.
---

# Application Security Review

## Required inputs

The authorized review scope, affected operations and assets, and available code and configuration.

## Execution steps

1. Scope assets, actors, entry points, and trust boundaries. Model the affected critical flows first, such as sign-in, session changes, payments, exports, webhooks, and administrative actions. Identify the authorized actor and exact resource, the enforcement boundary, and downstream effects.
2. Inspect relevant controls in the authorized source and configuration. Verify that object ownership, roles, and tenant scope are enforced server-side and independent of client flags. Review schema validation, output handling, parameterized queries, secret exposure, PII in logs or responses, rate limits, CORS, and outbound destination controls for URL-fetching or webhooks. Use [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) for defensive outbound controls and map applicable web requirements to the chosen OWASP ASVS edition.
3. Where the trust chain changes, inspect dependency updates and locks, base image provenance and pinning, signature or attestation verification required by the project, and the scope and lifetime of CI/CD credentials. Use NIST SSDF for development-process questions.
4. Prioritize observed control gaps by impact and the prerequisites supported by the evidence. Give a concrete defensive fix and a regression or automated control check limited to authorized fixtures. Separate source findings from unverified assumptions. Report the scope of checks and keep conformance claims tied to verified requirements.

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
