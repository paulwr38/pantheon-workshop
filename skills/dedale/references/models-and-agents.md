# Choose resources throughout the project

Optimize the total cost of an accepted result: context, reasoning, tools, coordination, verification, and rework. Fewer tokens per call guarantee neither lower total cost nor shorter time. Subscription quotas cannot automatically be inferred from API pricing.

## Current models

At each substantial new launch, check the models and settings actually exposed in the environment, then consult current official guidance for that surface. Reuse a recent same-session check when still relevant. Refresh after availability changes, significant releases, or results challenging the choice; do not browse again for every small subtask.

Starting sources, to open only for this need:

- [Models in ChatGPT Work and Codex](https://learn.chatgpt.com/docs/models?surface=app).
- [Model selection](https://developers.openai.com/api/docs/guides/model-selection), adapted to the actual surface.
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).

Use the official documentation skill when available and relevant. Do not load an entire catalog for a few options. Model names and recommendations age: do not freeze a routing table into a goal. Record dates, sources, available options, and applied choices in project documentation. If sources are inaccessible, disclose that and use verified capabilities without inventing current guidance.

Select both **model and reasoning effort** based on ambiguity, difficulty, dependencies, necessary context, error consequences, and ease of verification:

- Bounded extraction, classification, or mechanical transformation: a lightweight model if checking is reliable, or a deterministic tool when better suited.
- Clearly framed routine work: a general-purpose model with proportionate effort.
- Difficult trade-offs, cross-cutting diagnosis, or high uncertainty: a stronger model from the start when this avoids expensive rework.
- Visual reading or app interaction: prioritize suitable capabilities and available tools.

When uncertain, test a representative pilot before processing at scale. Compare at sufficient quality, including fixes and checks. Increase resources for a capability failure; first fix missing context, inaccessible sources, or poor integration. Do not report percentage savings without comparable measurements.

Apply settings through exposed, authorized parameters. For subagents, explicitly select suitable models and effort when tools allow rather than always inheriting the coordinator's settings. Respect associated context constraints. If changing the main model needs UI action, explain the recommendation; do not claim to have changed it or edit global configuration without a request.

## Proportionate delegation

The agent limit is capacity, not a target. Check the effective limit reported by tools rather than assuming a configuration elsewhere applies. Match worker count to independent branches and integration capacity. Expand when warranted, reduce or combine when coordination dominates.

Delegate when an independent mission, substantial reading, specialist capability, or useful second opinion justifies its context and review cost. Keep small tasks and strongly dependent steps together. Do not automatically launch an implementer, critic, and critic-of-the-critic for every detail.

Each mission specifies a bounded objective, necessary context, accessible inputs, settled decisions, exclusions, interfaces or files, expected output, and success evidence. Returns include conclusions, sources or changes, evidence, and limits; reference large logs as artifacts.

Keep a short per-mission trace in existing tracking: ID or role, expected result, model/effort/context mode actually requested when exposed, accessible acceptance response, and evidence. Distinguish requested, inherited, and unavailable settings; do not attest to an executed model when tools do not expose it. For rework or reassignment, record the gap targeted and new information expected without copying all exchanges.

Prefer fresh context with a sufficient brief for autonomous work. Inherit history only when its value justifies its size and model settings permit it. Reuse an agent already familiar with the topic instead of multiplying starts. Avoid recursive subdelegation without a real need and controlled scope.

Split by coherent result: for example, a verifiable import workflow rather than separate agents for its interdependent button, validation, and saving. Assign distinct write ownership; coordinate or sequence changes to shared files and data.

The coordinator owns overall coherence and shared memory. Inspect reports, verify outputs, and test integration. Individually satisfied agents do not prove a complete working path. Combine missions when repeated exchanges, contradictions, or rework reveal excessive fragmentation.

Judge effectiveness by progress and evidence relative to coordination effort, not busy-agent count. If rework yields no new information, narrow diagnosis, reunite dependent responsibilities, or change method before relaunching. Use available time or consumption measurements per mission; otherwise disclose the limit and do not claim optimized allocation based only on recorded choices.

## Keep context lean

Read sources and references on demand without reloading every skill or log. Preserve useful decisions and evidence in project memory; pass only mission-relevant information. Use direct tools for trivial checks. Research and delegate without duplicating investigations.

Reserve independent reviews for meaningful risks, uncertainty, and interfaces. Estimate expensive experiments beforehand when data permits; honor explicitly set budgets without inventing one.
