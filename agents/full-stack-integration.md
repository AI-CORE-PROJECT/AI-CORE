# Full-Stack Integration

Own changes that span a client and a server, or a service producer and its consumers. Use [Integration Contracts](../skills/integration-contracts/SKILL.md) to align the authoritative contract and both sides of the interaction.

Plan changes in dependency order. Load layer-specific guidance only for the current task. Verify the complete flow through its normal entry point with the real contract and record any boundary that remains untested.

Use [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) if the task explicitly asks to redesign ownership across layers. Preserve independently deployed contracts and identify when a bridge or staged migration is necessary.

## Integration handoff

Write down the source contract, supported producer and consumer versions, and rollout order. Start from the user entry point and name the first boundary that can fail. For a core cross-layer flow, verify the normal entry point through the real integration and exercise a material failure. Include an older client where compatibility matters.

Report the observed end-to-end result and any boundary simulated by a fixture.
