# Tool Selection and Field Semantics

Read relevant sections to select tools and avoid field misuse. This is neither an exhaustive parameter table nor a whitelist. Use current MCP definitions for required fields, types, enums, limits, and availability; consult the [official index](https://docs.appgrowing.net/mcp/tools.html) for semantics. Prefer account-rule pricing; if absent, unsuccessful, or missing prices, use [official pricing](https://docs.appgrowing.net/mcp/installation/) or suitable valid cache. Verify unclear names/semantics rather than inventing old/new mappings.

Paths below start from the stated business object and omit protocol wrappers; they are not guaranteed complete JSON root paths. Inspect actual structures first. Identify inputs by tool + field, and outputs by source tool + path. Identical names do not establish identical meaning.


## Account Rules and Balance

| Tool | Purpose |
| --- | --- |
| `getToolPermissions` | **Tool permissions** — list the tools available to the current account and the cost of each tool in AI Points. |
| `getPointBalance` | **AI Points balance** — check the current account’s remaining AI Points. |
| `getMcpChunk` | **Continue retrieval** — when a query result is too large to return at once, retrieve the next portion of the same result. |

`getToolPermissions` returns billingMode/unitPoints; `getPointBalance` returns remainingPointBalance as an integer string. Both have no point charge and no business arguments. byCall is per invocation; byLimit is effective requested limit (or converted requested ID count), not actual returns; free is zero. Missing/nonpositive limit uses default page capacity, capped by the tool maximum. Resolve defaults/caps from current definitions. Retain source/time and account context; no embedded prices.

## Selecting Tools by Research Question

| Question | Common tools | Selection guidance |
| --- | --- | --- |
| Identify/discover active products | appAdRankings | Identify only when a needed brand ID is missing; not a mandatory precursor to creative research. Do not overfetch identity candidates. Sorting defines “top” |
| How does ad/creative volume change? | adVolumeTrends | Check dimension/granularity; ad and creative counts may need separate calls, not both by default |
| Period media/market structure | mediaOverview, regionOverview | Appropriate for priorities, not sufficient for evolution |
| How does distribution evolve? | mediaTimeline, regionTimeline | Use for change questions; do not force pairs with overviews |
| Ad formats, creative types, or ratios | adFormatOverview, creativeTypeOverview, creativeFormatRatio | Placement/format, content carrier, and aspect ratio differ |
| Find/analyze creatives | searchAdCreatives | Combine relevant product/category, dates, media, geography/content filters; specify sorting/quantity |
| Narration, benefits, AI interpretation | creativeAIAnalysisData | Game/app creatives only. Reuse matched IDs; returns may contain partial segments/labels |
| Working media URLs | creativeResourceUrl | Reuse valid URLs/files; material IDs are not resource keys; video/poster may cost separately |
| Benefit words/topic discovery | Match currently available capabilities; assume no name | Do not invent an unavailable tool or infer period trends from word semantics |
| Related products/company portfolios | similarApps, developerAppOverview, publisherAppOverview | Related does not mean direct competitor; catalogs are not period rankings; distinguish company ID types |
| Lifecycle/audience | appLifecycle, audienceBreakdown | Only when relevant; verify phase dates/audience windows separately |
| Downloads | appStoreDownloadRankings, googlePlayDownloadRankings | Distinguish single app/brand, windows, downloads/store ranks/ad activity |
| Enums/chunks | filterOptions, getMcpChunk | Query only missing valid enums; chunks are not business pages |

The table does not restrict new tools. Verify purpose, arguments, semantics, and billing before use; no prior local listing is required. Add important new semantics/confusions when useful, without copying old mappings/limits to new tools.

## Identity and Scope Fields

Identify the entity before binding target parameters. Paths are examples, not complete return schemas or fixed argument mappings.

| Entity | Example source | Do not substitute |
| --- | --- | --- |
| App brand | appBrand.id; download app.app_brand_id | Bundle/store app, developer, or publisher IDs |
| Store app | id/type in the same appBrand.apps[] or download app record | IDs/types from different records; brand types for an app type |
| Developer/publisher | Corresponding developer.id/publisher.id | Each other; similar names do not prove identity |
| Creative | Search material.id; download topClip[].id | Keep complete existing suffixes; not video_shot_id, resource ID, or key |
| Video segment | topClip[].video_shot_id | Not the full material ID for materialIds |
| Resource | creative.resource[].path/poster | Distinguish paths, URL keys, and material IDs |

Brand input names may include appBrand, appBrandId, brandId, or propId. id/ids/type meanings depend on tool and mode. Bind against current definitions, not copied requests. Some brand modes still need id or associated-app parameters. Reuse IDs with entity type and provenance recorded.

Distinguish scope fields:

- purpose is promoted-object type, category is store classification, appStyle is product style. Shared classification does not establish the same gameplay.
- Input area usually means delivery market; developerArea means developer origin. Returned area may mean brand origin: inspect nesting.
- Verify media, platform, platformCampaignType, and store-app type separately. Do not reuse store type codes 101/201 for platform, creative.type, or searchDsl.type.
- language/asrLanguage concern creative/narration language, not geography or conversation language.
- keyword/accurateSearch control matching, not verified identity. searchDsl.type is a matching operation, not store type.

## Enum Values and Applicability

Query filterOptions only for missing valid enums. Use the target's current encoding, not display names or output serialization copied into inputs.

Common differences: areas use cc, languages code, ratios ratio.code, word classes wordAttr.attr; media/formats commonly use id. Inspect actual returns. Check purposeList/disabled where present; appStyle.purpose must match the query. Ratio category is not a store-category ID; duration enum IDs are not seconds. Read new enums from actual definitions, not just these examples.

## Metrics, Sorting, and Samples

Distinguish ad counts, creatives, estimated impressions, active days, downloads, and outcomes. Interpret dimension with actual labels: ad-ID deduplication and resource deduplication are different. Do not assume identical denominators across tools. Media/geography/date groups may overlap and cannot be summed into period-unique totals.

`impression_inc_2y_desc` ranks **estimated cumulative creative impressions**. Date filters select creatives with ad records in the window; `impression_inc_2y` is not impressions generated within that window, and its name does not establish “two-year incremental impressions.” Results are creatives active during the period ranked by cumulative impressions, not creatives ranked by impressions produced during that period.

| Common ordering | Meaning; check current allowed values |
| --- | --- |
| impression_inc_2y_desc | Estimated cumulative impressions, descending |
| cnt_ad_id_desc | Associated ads, descending |
| cnt_dt_desc / cnt_dt | Active days, descending / ascending |
| max_dt_desc / max_dt | Last seen, descending / ascending |
| min_dt_desc / min_dt | First seen, descending / ascending |
| similar_cnt_desc | Similar-creative count, not effectiveness |
| _score_desc | Search relevance, not impressions |

Match ordering to the question. Associated-ad scale is not persistence. Check first-seen direction and actual dates for new-in-period claims. Newness does not prove testing intent; longevity/high impressions do not prove performance. Use supported active-day metrics for persistence.

Preserve thresholds such as `>10M`, without invented precise values or significant differences. material.duration, minDuration/maxDuration, and resource video duration may have different units; check active days versus seconds. Sample size/allocation is a research choice, not page capacity.

## Common Return Fields

These are easily misread semantics, not guaranteed fields/types/structures. Verify same-named fields independently for new tools.

| Field/context | Meaning |
| --- | --- |
| Search material.duration; resource duration; segment beg_ts/end_ts | Active days; resource seconds; segment start/end seconds. Resource width/height are px |
| material.startDate/endDate; advert_history.min_dt/max_dt | Creative/brand monitoring bounds, not requested window or launch dates; not continuous activity |
| cnt_ad_id, similar_cnt, impression_inc_2y | Associated ads, similar creatives, cumulative impression estimate; not interchangeable outcome measures |
| adverts, material_cnt, video_shot_cnt, media_total | Ads, creatives, video segments, media counts; do not transfer definitions blindly across tools |
| download_cnt, ad_cnt | Downloads and ads, not store free-chart positions |
| Directory area | appBrand.area: brand origin; appBrand.developer.area: developer origin; outer item area may mean delivery geography |
| Trend total, trend[].dt/data | Total and labeled series depend on dimension; do not add daily new to daily total. version_update is an event, not ad count |
| Media/region timeline dt/data | May contain “name:count” text; displayed names are not media IDs/region codes |
| adverts, material, percent | May contain thousands separators/percent symbols; material=null is not zero; distinguish counting dimensions |
| Audience genderName, ageRangeName, percent, cnt | Preserve Unknown/missing combinations. cnt deduplicates ad-user associations by ad ID: repeated touch by the same ad to the same user counts once; the same user reached by different ads counts per ad. Not unique users |

Media percent divides by the sum of media associations within scope. An ad/creative associated with multiple media counts in each, so percentages are not brand-unique shares or budget shares. Creative-type percentages may not sum to 100%; Top N is not necessarily exhaustive. Do not normalize or invent “other.” Audience data does not establish installed, paying, or converted-user composition.

## Creative Filters

Business distinctions only. Verify supported inputs/defaults/types/enums against the connection; new tools do not automatically inherit them.

| Input | Meaning/condition |
| --- | --- |
| creativeType | Carrier, not ad format or aspect ratio |
| format | Ad format, not video/image carrier |
| materialRatio | Aspect ratio; ratio.code |
| videoTime, resourceElement | Duration enum and visual tags; tags do not prove complete observation |
| isNew, isNewAd | New creative/ad relative to selected dates; new ad is not necessarily a new creative |
| isPre | Product has/had preregistration; does not place every returned creative in that phase |
| asr, asrLanguage | Narration marker/language filters; input asr is not returned interpretation text. Marker does not promise transcripts; missing recognition does not prove no speech |
| hasCooperate | Creator-cooperation marker, not all celebrity, live-action, or streamer formats |
| excludeLowQuality | Quality exclusion, not low impressions |
| resolution, isCreative, isViolation, hasPpid, postpage | HD, innovation, violation, custom product page, original post; apply only as needed |
| appCashWay | Monetization; do not infer solely from content |
| marketingWord | Word text from word.name, not word.id |
| isW2a, excludeW2a, campaignTypeCombine | Related promotion-mode filters; follow current dependencies and avoid incompatible objects |
| blockIds, blockAppIds | Exclude creatives/promoted objects; verify ID type/scope |

Do not enable every filter. Target-form-only samples are not full-population prevalence denominators.

## Dates, Pagination, and Responses

Recorded business rules supplement definitions. Resolve conflicts with current connection/official descriptions instead of silently overriding. Available history does not mean complete records for every account/product.

| Tool | Date/granularity reference |
| --- | --- |
| appAdRankings | At most 90 days per request, not necessarily only the most recent 90 days; check accessible historical boundary separately |
| adVolumeTrends | All available history, not the ranking's 90-day limit. Spans over 365 days switch to calendar weeks; weekly value is that week's total ads. Verify week start, partial weeks, and deduplication |
| mediaTimeline, regionTimeline | All available history; recorded start 2021-02-19. Spans over 365 days switch to weekly. Verify weekly values/boundaries/partial weeks separately, not by copying trend semantics |
| mediaOverview, regionOverview, adFormatOverview, creativeTypeOverview, creativeFormatRatio | All available history, selected-window statistics; check deduplication and denominators |
| appStoreDownloadRankings, googlePlayDownloadRankings | timeType=daterange: recent 7/15/30 days, end no later than yesterday. Historical months use month. Verify current format; do not assume arbitrary historical windows |

Do not apply these limits to audienceBreakdown. A product-page “180 days” hint does not establish whether MCP has a fixed recent window or an arbitrary maximum. Check when needed.

- Verify date formats/endpoints, timezone, updates/backfill, request span, retention, and granularity independently. Supply required dates even when their descriptions mention defaults; defaults are not maximum ranges.
- Do not apply ranking limits to trend/search tools. Weekly long-range responses do not imply inaccessible history. Split for daily detail only when necessary and approved.
- If startDate/endDate coexist with isAllDate, verify priority. Monitoring start and lifecycle events do not establish launch or retention boundaries.
- page is a business page; limit constrains returns. Defaults/maxima are not required sample counts or reasons to fill pages for worst-case pricing. total usually means matching total, not this request's billable quantity. Check whether pagination exists.
- Read page/batch capacities from current definitions, not a maintained local list. Enforce approved usage using supported mechanisms. Keep filters, ordering, and page size stable across a group; deduplicate full IDs and stop at target or exhaustion. Capacity is not default study size.
- Business roots may retain old names: materialList, topAppBrandList, appDownloadList, advertTrend, mediaLaunch, regionLaunch. Root names do not determine registered tool names.
- getMcpChunk continues an existing response, not business pagination. Verify billing; free chunks do not mean free new pages. hasMore=false means that response is read, not that all business pages are retrieved. Expired-cursor reruns need applicable explicit retry authorization.
- Parse thousands separators/percent signs; null is not zero. Top N may be incomplete. Verify percent denominator without forced normalization or invented “other.”

## Creative Details and Media Links

Use `https://appgrowing-global.youcloud.com/material/{id}` with the actual full material ID, such as search material.id. Preserve its value; do not substitute brand/resource/key or invent suffixes. Attach as a review entry for cases/findings. Access depends on account permissions; a link does not prove full viewing.

Constructing detail links requires no MCP query or creativeResourceUrl call. Detail pages are not raw-media URLs. Reuse valid URLs/files; obtain needed media resources under approved usage. A detail link is not acquired media evidence.

## Creative Analysis, Resources, and Company Data

### Creative Interpretation

creativeAIAnalysisData.materialIds takes full IDs; check current batch limits. Reuse existing IDs rather than searching again. Returned id matches requested material IDs; asr contains narration/visual recognition text and sellPoint contains benefit/AI interpretation. Returned asr differs from search's filter input.

Map by returned IDs, not array positions. Only materials with recognition results appear; record requested IDs that are missing and distinguish errors from successful empty recognition. Displaying fewer examples does not reduce already approved per-material analysis.

### Resource Keys and URLs

creativeResourceUrl.key comes from the final path/poster segment in creative.resource[], including filename/extension, not material.id or resource ID. Reuse valid URLs/files. Request only needed video/poster keys, not both automatically. Poster-only resources provide covers; video needs nonempty path. Check batch capacity dynamically.

Returns are URL string arrays corresponding to key order. Do not shift pairings when entries are missing. Refresh expired URLs only under approved usage. A returned URL is not observation; do not publish signed links.

### Selling-point Field Semantics

word.id is a word ID; word.name is its text. Search marketingWord uses text. wordAttr is classification, using filterOptions wordAttr.attr where supported, not a word ID. The verified word-query description has no brand/date filters, so do not use it for brand/period popularity rankings. This reference does not declare an unreleased name/tool available. Verify actual capability, name, and window.

### Related Products and Companies

similarApps.key controls related-product groups; returned site means same developer, global means global packages, and similar means similar products. It is not a resource key. Interpret appCategory by current definition; not all related apps are direct competitors.

Returned app may be a store App (id/name/type) or AppBrand (id/name/types). Reuse according to entity/source. has_advert indicates advertising, not necessarily activity in the research period; check input-filter/attached-data meaning separately. Similarity/cumulative downloads are not period ad rankings.

Do not swap developer/publisher IDs by similar names. Without date/area filters, publisher catalogs describe associated products and their returned windows; recent priorities need same-period data. One entity is not a full corporate group. Unspecified catalog, related-product, audience, or word windows do not establish period comparability.

## Product Identification and Query Execution

If supplied product information is insufficient, request an applicable full name, store link, bundle/store ID, or developer, not all fields or paid guesses. Reuse valid IDs. Creative-only queries may verify associated identity from returns, without a mandatory ranking lookup. Identify only when an internal ID is needed and absent; justify multiple candidates. Check name, developer, identifier type, and necessary platform relationships. First result is not automatic identity; combining platforms does not automatically add lookups.

Execute dependencies under the approved plan, binding IDs without changing other parameters. Record requests/returns. On failed identity or gaps, use approved follow-ups only; otherwise clarify or request approval. Complete required retrieval, skip untriggered branches, and record exhaustion/stopping conditions.

Use the same plan for quoting and execution: scope, metrics, sorting, arguments, dependencies, usage, prices. Mark unknown IDs pending. Define triggers/stops for pages, date segments, compatibility adjustments, retries, and follow-ups. Query filterOptions only for missing valid enums.

Check coverage, granularity, units, duplication, and valid samples. No records do not prove no advertising. Read response chunks before analysis; new business pages follow approved usage. Pause subsequent paid requests if returns exceed plan or filters seem ineffective. Expired cursors, errors, timeouts, and empty results do not establish free retries or extra authorization. Do not debug repeatedly without new evidence.

Interpret evidence around decisions. Separate facts, inferences, and estimates. Apply the metrics/deduplication above; preserve conflicting sources and explain choices rather than forcing agreement or mixing denominators.

Check titles, summaries, and body against evidence. Concentrated ad deployment is not concentrated spending. High/stable activity alone does not prove a “cash cow,” profit, revenue, or growth contribution. Such claims need independent evidence; otherwise describe observed advertising roles. Write zero records as no returned ads within the monitoring scope. Label unverified campaign-event, ingestion-delay, or geographic-reuse explanations as inferences; do not discard data or assert motives on that basis.

Lead delivery with conclusions/recommendations and assess agreed outcomes, actual coverage, and key gaps; link major findings to record IDs/files. See [project records](sources-and-records.md#project-records-and-reuse). Quote additional research under [pricing and approval](sources-and-records.md#pricing-and-approval); do not expand merely to fill a report.
