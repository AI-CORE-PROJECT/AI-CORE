---
name: agent-skill-authoring
description: Learn a repeatable practice by checking coverage, creating a personal resource, or proposing a change.
triggers: [/learn]
covers: [clarification, design, implementation, verification]
---

# Agent and Skill Authoring

## Objective and role

Turn a successful iteration or a user-described technique into a reusable practice, grounded in the observed result and the conditions that made it work.

## When to activate

Activate this route only when the user's message starts with the exact command token `/learn` after optional leading whitespace, followed by whitespace or the end of the message. Treat mentions within prose, quotations, links, or code as discussion. For a bare command, ask what worked and what the user wants AI-CORE to learn. Use relevant results already visible in the conversation. Distinguish observed outcomes from intended behavior, and ask only when missing details affect coverage, permissions, or acceptance criteria.

## Allowed skills

- [Skill Creation](../skills/skill-creation/SKILL.md) for a missing reusable procedure.
- [Agent Creation](../skills/agent-creation/SKILL.md) for a missing recurring responsibility with its own deliverable and activation criteria. Create both only when the responsibility also needs its own procedure.

## Acceptance criteria

1. Extract the reusable practice, activation conditions, constraints, and observable evidence. Inspect relevant agent and skill metadata in the project, personal, core, and optional library layers. Open related instructions when a header alone cannot establish coverage. Library inspection here is read-only and does not select it for execution.
2. If the practice is already covered, name the resources and explain which instructions apply and when to reuse them.
3. If an existing personal resource needs improvement, return a Markdown proposal directly in the chat. Use the user's language for headings and explanatory text. For Spanish, use the following structure once per affected resource:

   ```markdown
   ### Propuesta de mejora
   **Recurso:** <Agente o Skill, nombre y ruta>
   **Brecha:** <Qué falta y qué se observó>
   **Contenido de mejora:**
   <Texto concreto listo para insertar o sustituir, con la sección de destino>
   **Verificación:** <Resultado esperado y caso vecino>
   ```

4. If a distinct reusable capability is missing, create the smallest new personal resource that covers it. If core, library, or project resources cover part of the practice, reference the applicable existing guidance and supplement the gap. Use the creation skills to add the new files and their index cues. Check names, relative links, a matching route, and a neighboring route. Report the created paths and verification.

## Limits

Preserve existing agent and skill definitions in every layer. Return proposals only for personal agents and skills under the AI-CORE root `agents/` and `skills/`. Proposals exist only in the chat. Applying a proposal requires a separate user request outside this route. For new resources, write only the new personal files and their corresponding index cues. Avoid collisions, keep project-specific dependencies conditional, and follow governing permissions. Capture reusable instructions without copying secrets, private data, or sensitive project details.
