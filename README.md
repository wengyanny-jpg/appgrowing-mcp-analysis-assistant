# AppGrowing MCP Analysis Assistant

Version 1.0.0 · Updated December 3, 2026

Turn research goals into actionable plans with AppGrowing MCP. Use current tool capabilities and official workflow examples to explain the approach, expected outcomes, required data, and estimated AI Points. Retrieve data after approval and deliver traceable findings and recommendations.

## How it works

**Proposed scope → Research approaches and expected outcomes → Tool usage and cost → Approval**

Compare approaches when meaningful alternatives exist; use one plan when the method is already clear. Users can select, combine, or adjust approaches. Research goals determine coverage and depth.

- Clarify objectives, scope, sample size, and analytical depth.
- Treat one-task quantity, budget, or scope changes as task-local unless the user explicitly establishes an ongoing preference. State sample allocation per product, period, market, or total, and label inferred scope as proposed.
- Recommend research approaches grounded in current capabilities and relevant workflows.
- Explain tools, purposes, quantities, and estimated AI Points using verified parameters and pricing.
- Obtain approval before paid queries and before adding usage, expanding scope, or replacing key metrics.
- Reuse valid identities, creatives, and results; retain raw data and query records for follow-up research.

Supports tasks within AppGrowing MCP capabilities, including discovery, competitive research, advertising, and creative analysis. Methods and deliverables adapt to the goal rather than a fixed report template. User-facing output follows the user's specified or primary language.

## Requirements and installation

Use an agent that can load skills or local instruction files, and configure AppGrowing MCP following the [official installation guide](https://docs.appgrowing.net/mcp/installation/). Account access and the active connection determine available tools and data. The optional calculator uses Python 3 standard-library modules only.

Download the skill ZIP from Releases or obtain the repository files. Import the complete `appgrowing-mcp-analysis-assistant` folder using your host's installation procedure, keeping `SKILL.md`, `references/`, and `scripts/` together. Installation locations vary by host. Responses follow the user's language. Explicitly request this skill for your first research task.

No API key is bundled. Manage credentials through your host and MCP configuration; never commit them to the repository.

## Example prompts

> Use appgrowing-mcp-analysis-assistant with AppGrowing MCP to discover AI photo-editing apps worth researching in Japan. Explain why each candidate merits further study.

> Analyze the eight video creatives with the highest estimated cumulative impressions among Duolingo ads active in the US over the last 30 days. Compare humor, character use, and calls to action.

> Compare Temu's UK ad creatives last month and this month through the latest complete day. Focus on promotions, product presentation, and spoken messaging.

> We are launching a sleep app and have 12,000 AI Points for US competitor research. Recommend approaches and estimate costs. Do not run paid queries yet.

For follow-up work:

> Use the creatives and evidence already retrieved to propose three directions we could test. Explain any additional queries before running them.

These are example requests, not verified product results, fixed sample sizes, or price quotes.

## Pricing, access, and evidence

Use `getToolPermissions` to obtain account-available tools, billing modes, and applicable rates, and `getPointBalance` for the remaining-point snapshot when needed. Both queries have no point charge. If rule queries are unavailable, unsuccessful, or missing relevant prices, use official pricing or a suitable verified cache. Public prices do not establish account permissions. Check remaining points before a paid stage when balance queries are available. Available balance does not authorize execution.

For `byLimit`, charges use the effective requested `limit` or converted requested ID count, not actual returned records. Missing/nonpositive limits use the tool default capacity, capped at its maximum. Short or empty results do not automatically reduce the request charge. `byCall` charges per invocation; `free` does not charge points. Estimates depend on verified billing rules and planned usage; actual charges follow the account bill. This skill guides the agent: it does not enforce billing limits or reserve points on the server. Behavior may vary by model and host.

Creative date filters select creatives with advertising records in the requested window. Cumulative impression ranking does not measure impressions generated within that window. Distinguish facts, inferences, and missing evidence. Ad volume does not establish budget or conversion performance, and AI interpretation does not prove full-media observation.

## Files

- `SKILL.md`: task routing and workflow.
- `references/research-design.md`: approaches, sampling, and plan presentation.
- `references/tools.md`: tool selection and field semantics.
- `references/sources-and-records.md`: sources, pricing, records, and reuse.
- `scripts/estimate.py`: optional cost arithmetic and request comparison.

The installation ZIP contains these runtime files only. Repository documentation and feedback templates are not required reading for every research task.

## Feedback and resources

Use repository Issues to report the host, model, skill version, full prompt and relevant context, expected and observed behavior, and redacted query details when applicable. Never attach API keys, authorization headers, private customer data, or signed media URLs.

- [Installation and pricing](https://docs.appgrowing.net/mcp/installation/)
- [Tool index](https://docs.appgrowing.net/mcp/tools.html)
- [Workflow examples](https://docs.appgrowing.net/mcp/workflows/)

Current version: **1.0.0**. See [CHANGELOG.md](CHANGELOG.md).
