# Sources, Pricing, and Project Records

## Initial Setup and Source Verification

In a new environment, first read the [official installation guide](https://docs.appgrowing.net/mcp/installation/) and current tool metadata. Do not test connections with paid calls. If disconnected, explain setup and continue feasible planning. Do not expose or store credentials.

Current MCP descriptions and inputSchema determine available tools, required fields, types, enums, and dependencies. Consult the [tool index](https://docs.appgrowing.net/mcp/tools.html) and [field semantics](tools.md) as needed. Prefer applicable prices from account-rule queries; if absent, unsuccessful, or missing relevant prices, use official pricing or valid cache. Bundle no fixed whitelist, complete schema snapshot, or price list. Verified new tools can enter plans.

Use `getToolPermissions` for account tool permissions and AI Points prices, and `getPointBalance` for the remaining balance. Check their current definitions before calling. Design executable plans within account access and applicable rates, units, and conditions, without rereading public prices unnecessarily. Record the source tool, a nonsensitive account/connection context identifier, response location, and timezone-aware retrieval time. Never retain API keys. Resolve unclear units/conditions without guessing. Balance is a snapshot, not budget approval or a reservation.

The available `getToolPermissions` and `getPointBalance` tools require no business arguments and have no point charge. The former returns plans and tools[].name/billingMode/unitPoints; the latter returns plans and remainingPointBalance as an integer string, to be converted to an integer for comparisons. Match plans by appId for multiple business lines and retain connection context. Do not mix accounts or publish enterprise identifiers/balances with the skill. When all tools needed for the task are non-billable, an execution-budget balance recheck is unnecessary.

For vague goals or unfamiliar methods, find and read relevant pages from the [Chinese workflows](https://docs.appgrowing.net/mcp/workflows/zh/) or [English workflows](https://docs.appgrowing.net/mcp/workflows/). Prefer Chinese for Chinese conversations; use English when no corresponding official language entry exists for other languages. Explain in the user's language. Do not guess detail URLs or traverse the whole catalog. Example markets, sample sizes, and tool chains are neither defaults nor authorization.

Examples inform methods, sources, and reasoning, not just tool selection. Do not claim to have read inaccessible content. Try another available public-page reader; if still unavailable, plan from current capabilities while retaining relevant choices.

Prefer valid cache and known official links; search to locate unknown relevant pages. After a source fails, try one alternative reader. If that also fails and no new lead exists, stop repeated searches, opens, and waits. Unverified prices remain tentative; missing examples need not block otherwise supported planning. Do not prolong planning by repeatedly changing search terms.

Visible tool definitions do not establish successful data retrieval. Describe only checks actually completed.

## Pricing and Approval

After scope, methods, and expected outcomes, show tool, purpose, calls or billable requested quantities, verified rate, and estimated AI Points. Concentrate “quantity × rate = estimated AI Points (tool)” in the cost table. Label approach ownership/totals; combined plans count shared retrieval once. Multiply per-call rates by calls; byLimit rates cover effective requested quantities across every page, batch, and request, not only selected, deduplicated, or displayed results. Disclose requested billing quantities and planned bounds, without promising a server cap.

byLimit charges the requested limit, not actual returns. Missing or nonpositive limit uses the tool default page capacity, capped at its maximum. ID-list tools convert the requested ID count to limit, also capped. Sum effective billable quantities per request; explicitly request approved quantities. Short/empty results, deduplication, or fewer displayed cases do not automatically lower charges. byCall charges per call; free has no charge. Unknown rules are not free, and limits do not transfer across tools.

Narrative retrieval, interpretation, resource, and display quantities must match the quote; explain differences. Include required identification, same-period filtering, and ranking evidence. An unbound ID is a dependency, not a reason to omit necessary trend analysis as optional. If uncertain, quote a verification stage and state later work remains.

Include filterOptions only when needed valid enums are missing. Include known necessary resource retrieval in base costs; otherwise quote conditional usage and triggers. Separate optional/back-up costs. Cite price source/date and state that actual charges follow the account bill. Use the optional [calculator](../scripts/estimate.py) for complex arithmetic or budgets; see [usage](#cost-calculator). Retain essential evidence before making budget trade-offs. Other paid services need separate pricing and approval.

For staged quotes, state the current executable stage's cost and outcome. If future usage is unknown, explain billing basis without an invented full total. Both quote and approval question must identify the authorized stage. Quote the whole task directly when possible.

**End the turn after presenting a plan awaiting approval. Run paid tools only after explicit agreement.** A clear selection of a fully priced plan can approve execution in context; no fixed phrase is required. Preferences, tentative prices, unpriced combinations, unclear selections, remaining budget, and past tasks do not authorize new research. Do not reconfirm unchanged approved steps. Explain and approve changes to scope, tools, usage, key metrics, or cost; do not shrink approved work yourself. User-requested reductions or presentation changes need no repeated approval. Price new combinations first; ambiguous agreement does not approve every approach. Confirm only pending decisions, adapted to one plan, alternatives, or a stage.

## Caching and Source Failures

Record successfully accessed URLs or metadata sources, language, timezone-aware verification time, connection/version, and relevant facts. Search snippets and inaccessible pages are not full verification; failed attempts do not refresh timestamps.

Documents, examples, and backup prices default to a seven-day local cache, refreshed earlier for changes, conflicts, or requests for current information. Seven days is a local policy, not an official update commitment. Current connection metadata outranks old schema snapshots. Perform initial checks in new environments; record account/plan-specific prices separately.

When account-rule queries are available, refresh for each new quote; reuse unchanged results within the same plan. Refresh balance before execution when possible. If prices or available tools change, update the plan and reapprove affected scope/cost. After failure, suitable valid records matching account/connection may serve as disclosed non-live backup. Public prices do not prove permissions or account-specific rates. Valid account returns take precedence over public standard prices; investigate internal inconsistencies.

When the user reports a price change, stop directly quoting the affected old cache. Refresh account rules first, or official pricing if unavailable. If sources still disagree, explain and confirm the applicable basis; affected prices remain tentative. Record user reports, tool returns, and website verification separately. Do not claim unverified information was verified on the website, or ignore a known conflict merely because a page was just read.

Use appropriate verified records on access failure, explaining impact. Without valid prices, provide only tentative, non-executable quotes for affected tools. Missing examples need not block a plan with sufficient capability, price, and scope evidence. Disclose unverified methods and avoid unsupported full-study promises.

## Project Records and Reuse

Retain parameters, raw responses, query time/timezone, page/chunk order, price basis, usage ledger, and skill version. Store cleaned results separately and maintain identity/evidence indexes. Archive media, frames, and transcripts actually acquired, not only expiring links. Do not pay for requery solely to archive. Never retain credentials or publish signed URLs.

Do not force reconciliation into every delivery. Explain material execution differences or answer cost questions from records. Without billing/server evidence, calculated consumption is not actual billing. Failed queries are not assumed free; incomplete delivery is not a saving.

Filenames/formats are flexible; maintain a small source index.

### Current Approved Plan

Keep a short plan for each paid study, optionally within existing records rather than extra tables/files for every call. Record:

- Task ID, plan version, and status; distinguish proposed from confirmed plans.
- Approved approach/stage, objects, markets, dates, metrics, sorting, depth, tool calls/billable requested quantities, estimated cost, and price basis.
- Triggers and stopping conditions for additions, pages, date segments, and retries; executed requests/raw-return locations and unfinished steps.
- Approval message reference or necessary quote, time, and the exact quoted version. Do not mark approval without a record.

Do not overwrite old approval evidence with a new proposal. On resume or model change, read the record and continue unfinished steps. Clarify only ambiguous approval details, not the whole study again. Without persistent storage, keep a session summary; if approval cannot be recovered, do not guess it.

### Source Types and Reuse

Check raw data parameters, time, and completeness. Historical reports remain tied to their original windows and traceable sources. Tutorials, customer scenarios, simulations, and demos inform methods, not current live MCP findings. Filenames, “live test” labels, and embedded HTML data do not prove provenance.

A credible report without raw data may be a disclosed secondary source, not verified raw evidence. Partial products/older periods support only corresponding claims. Recent questions require recent evidence. Read indexes/relevant passages rather than repeatedly scanning the whole workspace. Quote new retrieval separately.

| Record | Retain | Reuse conditions |
| --- | --- | --- |
| Identity | Name, developer, bundle/store ID, brand/app ID, platform associations, source/time | Same entity, ID type, environment; recheck ambiguity, failed IDs, or changed associations |
| Competitor list | Selection criteria, identities, scope | Still relevant; reassess “current leaders” |
| Enums | Tool/dimension, values, account/connection, source | Still supported; do not requery valid values |
| Query data | Full arguments, dates, dimension, sorting, time, pages, raw files, completeness | Scope/freshness match; new periods usually need retrieval |
| Creative evidence | Complete material/resource IDs, files, frames, transcripts, interpretation, coverage/source | Supports the question; partial labels do not become full-video observation |
| Preferences | Explicit long-term preferences and scope, such as market, platform, language, format; separate from single-task requirements | Check applicability. A one-task quantity, budget, or scope adjustment is not automatically a long-term preference. Preferences inform proposals, not overrides or cost approval |
| Prices | Rate, unit, conditions, source/time, plan differences | Prefer current account returns; backup must be valid and environment-matched |
| Access and balance | Available tools, balance, source/time | Recheck changed access; balance is a snapshot, refresh before execution when possible; no inherited authorization |

Reuse data, not automatic past permission or conclusions. Known IDs can remove identification costs, but new metrics may need retrieval. Existing creative evidence can answer new questions without repeated interpretation. Downloaded files remain usable after URL expiration. Refresh only when necessary and approved; video/poster keys may be billed separately.

## Cost Calculator

`scripts/estimate.py` checks arithmetic offline, with no network, credentials, embedded prices, or whitelist. It does not verify availability, authorization, or server billing control. Verify new-tool prices before input; unsupported units require an explicit calculation rather than a guessed conversion.

Keep task records in the project, not the distributed skill:

- Website prices: `source_url` is the official installation URL. Tool prices: `source_kind: "tool"` with nonempty `source_tool`, `connection_context` (nonsensitive account/connection identifier), and `response_ref` (raw-response location). Both need timezone-aware `verified_at` and `tools` keyed by tool name, containing `price`, `unit` (`call` or `item`), and `billing_mode`. Map billingMode=byCall to unit=call, byLimit to unit=item, and free to unit=call with price=0; map unitPoints to price. Preserve the raw billingMode/unitPoints. Retain conditions too; the script does not interpret tiers, subscriptions, or other formulas. Use other calculations if not expressible per call/record. Tool provenance must come from verified responses; hand-entered markers do not establish trust.
- Plan: `items` contain `tool` and positive integer `calls`. For item billing, retain the compatible field name `max_rows`, now meaning the total planned billable request quantity across all calls, calculated from effective limits or converted ID counts, not expected returns. Do not multiply this total by calls again. Record actual returns separately. `expected_rows` cannot reduce cost; if provided and different from max_rows, the script rejects the quote. Verify unknown defaults/caps instead of entering zero or guessing capacity.

```bash
python3 scripts/estimate.py --prices <prices.json> --plan <plan.json> --lang en
python3 scripts/estimate.py --prices <prices.json> --plan <plan.json> --budget <points> --fit-budget --json
```

Use `--lang zh` for Chinese; use `--json` and localize other languages. Budget sizing requires `repeatable` with `label`, one complete research unit's `items`, and optional `max_units`. Top-level `items` is fixed cost and may be empty in this mode. The script sizes only the supplied combination, not an optimal study or actual sample count. It rejects prices older than seven days, future dates, missing rates, and unknown units.

Optional complex-task argument comparison: only after user approval record `status: confirmed`, with `requests: [{tool, args}, ...]`. Keep proposed requests separate; compare with `--check-request <request.json> --step <zero-based-index> --json`. The script neither intercepts MCP nor tracks whether steps ran. Never rewrite confirmed plans to hide changes. Routine tasks need not create per-call files or run this check.
