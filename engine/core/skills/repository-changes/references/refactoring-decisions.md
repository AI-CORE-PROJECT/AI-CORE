# Refactoring Decisions

Read when a refactor changes responsibility, compatibility, or verification.

Identify the failure or maintenance cost before choosing a refactoring. Check the behavior through the normal entry point, including error paths and consumers, then rerun the relevant check after each meaningful step.

| Signal | Evidence to look for | Change to consider |
| --- | --- | --- |
| Duplicated logic | Two sites must enforce the same rule and have drifted or change together | Give the rule one owner and keep callers explicit |
| Long or deeply nested function | Input validation, calculation, and side effects obscure one another | Extract a cohesive phase or simplify equivalent conditions |
| Shotgun surgery | One policy change requires coordinated edits across multiple modules | Move the policy to the boundary that owns it |
| Hidden side effects | Readers or tests cannot tell when state changes, I/O runs, or an operation retries | Make the effect explicit and preserve its ordering and failure behavior |
| Speculative abstraction | Configuration, hooks, or an interface have no supported use beyond the current case | Simplify the implementation after checking callers and supported extension points |

Preserve public behavior and compatibility surfaces. A line count, duplication score, or complexity metric can identify where to inspect. Use observed impact to decide whether to change it. Keep unrelated cleanup out of feature and defect patches.

## Worked refactor

If order creation and retry each calculate the same eligibility rule, first exercise both callers with a denied and an allowed order. Move the rule to the existing owner and keep caller-specific side effects in the callers. Recheck both paths with the same fixtures, including whether a retry changes persisted state. Assess the result by counting the remaining owners of the rule and checking the cases that previously diverged.

[Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html) · [Catalog of Refactorings](https://refactoring.com/catalog/)
