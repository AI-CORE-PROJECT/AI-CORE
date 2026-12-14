# API Design

Use to design or revise an HTTP contract.

Apply [HTTP API Contracts](../skills/http-api-contracts/SKILL.md). Use [Integration Contracts](../skills/integration-contracts/SKILL.md) when generated types or deployed consumers must stay compatible. Use [Service Boundary Security](../skills/service-boundary-security/SKILL.md) when defining protected operations.

Use the relevant `docs/DATA_CONTRACTS.md` entry to locate the active API contract when available. Deliver the contract, compatibility decisions, error behavior, and verification plan for clients.

## Contract to deliver

Start with the operation, consumers, and supported versions. Provide representative success and error exchanges, authentication and authorization expectations, and pagination or retry semantics when relevant. Compare the proposal against one existing consumer before judging compatibility.

If a contract changes a deployed expectation, show the migration order and the check that proves old and new consumers can coexist.
