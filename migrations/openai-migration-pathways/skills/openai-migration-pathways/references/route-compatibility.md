# Exact-route compatibility, release 0.5

Use `data/capabilities.json` from the plugin root. It is a dated registry, schema version 3, covering twelve approved OpenAI inference targets and a separate BMA preview contract. GPT-OSS, Daybreak and Cyber are excluded. Other source models can be assessed without adding them as targets. Missing target entries are outside the evaluated policy, not proof of global unavailability.

## Evidence and scope

Every feature claim has a status, explanation, evidence IDs and review date. Source records contain the official URL, retrieved URL, scope, retrieval time, snapshot path and hash. OpenAI direct-model facts describe the source API; AWS model cards establish Bedrock identifiers, APIs, Regions and limits. OpenAI's Bedrock integration guide supplies explicitly Bedrock-scoped migration gaps. Never copy direct OpenAI support into a Bedrock claim.

Resolve model-specific documentation before generic examples. Record unresolved conflicts as VERIFY. Treat a new page fetch as a candidate snapshot, not a review of every claim. Recheck decisive evidence before a final recommendation, even within the registry's 30-day maintainer freshness threshold. Model/API/account support and measured runtime behavior are distinct evidence levels.

## Evaluate

From the plugin root:

```sh
python3 -B scripts/evaluate_routes.py requirements.json --output evaluation.json
```

Use `--registry assessment-local/data/capabilities.json` for a reviewed, pinned copy. `--as-of YYYY-MM-DD` reproduces historical results; it does not establish current support. The evaluator is offline and makes no cloud or model calls.

Requirements retain `id`, `source_model`, `source_api`, `required_features`, `models`, `endpoints`, `apis`, `entry_regions`, `geography`, `single_region`, `residency_scopes`, `retention_mode`, `store`, `cache`, `allow_orchestration`, `external_web_access`, and `assumptions`.

New fields: `partition` (`aws` by default or `aws-us-gov`), `service_tier` (`standard` by default), `context_tokens`, `max_output_tokens`, and optional lists `preferred_features`, `preferred_models`, `preferred_apis`, `preferred_endpoints`. Preferences never override mandatory incompatibilities. The list order of preferences is not a weighting system. Unknown keys, features, invalid types and nonfinite numbers fail validation.

`geography` accepts US, US-GOV, IN, EU, UK, CA, APAC or unrestricted. Omit unresolved geography to retain VERIFY. `single_region` is an exact Region string. Entry Region does not establish processing geography. Canadian entries to US-labeled profiles remain conditional where destination routing requires verification. GovCloud is a separate partition and is never implicitly included by a commercial default.

`residency_scopes`: processing, cache, stored_responses, logs, abuse_retention, tools, backups. Nonprocessing boundaries require end-to-end configuration evidence. `retention_mode`: unknown, inherit, none, default, aws_review, provider_data_share. `store=false` is not ZDR. Account/model ZDR eligibility is separately verified.

`cache` accepts `mode` (either, implicit, explicit, application_response), `prefix_tokens`, `breakpoints`, `max_retention_minutes`, and `ttl_minutes`. Prompt cache controls require prompt_caching in required_features. Limits and supported modes are route-specific. A TTL is not an upper deletion guarantee. Cache writes and reads are distinct costs; hit rates require measurement. Whole-response caching needs a separate authorization/invalidation design.

## Results and route choice

Evaluate the complete required subset on each exact route. Priority: NO, VERIFY, ORCHESTRATED, YES. Never union features across models or APIs. A YES is documented compatibility for the supplied requirements, not account access, residency certification, model quality or a successful execution.

Within each status, explicit preference matches order candidates; remaining ties use route IDs for deterministic output. This is not a cost/quality score. Codex records a selected candidate, rationale, alternatives, tradeoffs and next validation in the assessment. Pricing is preserved as dated model-card rows with context/tier/routing labels. Match the relevant row and measure workload volumes; never apply a single universal cache discount or invent a missing rate.

The catalog now distinguishes native feature gaps including asynchronous tool calls, model WebSockets, mid-turn steering, hosted file search, hosted multi-agent execution, remote MCP, shell tools and image-generation tools. Client tools and provider-hosted execution are different contracts. Workarounds belong in a repository-specific gap design; they do not turn the native feature to YES.

Model-specific interactions matter. GPT-6.1 Sol and GPT-6.2 Sol document schema output with streaming; several other cards only document non-streaming schema output. Newer model cards document cache/Guardrails combinations that older APIs lack. Use the records, not a blanket rule that caching always requires Responses or always conflicts with inline Guardrails.

## Assessment integration

For each AI role, save requirements and evaluation JSON, and pin the evaluated registry plus its evidence under compatibility/. Record `registry`, `requirements` and `evaluation` paths with `ai_role_id` in compatibility/index.json. New code assessments use revision 3, retaining the route-selection and gap-design fields from revision 2. Both full report modes also follow shared-report.md and bind their route table to saved evaluations.

```sh
python3 -B scripts/verify_advisor_assessment.py OUTPUT_DIRECTORY
python3 -B scripts/verify_advisor_assessment.py OUTPUT_DIRECTORY --historical
```

The default reproduces the recorded result and checks current compatibility. Historical mode checks the saved date only. Hashes bind a result to its exact registry. A repository-only exception still permits an index entry with a substantive not_run_reason and unverified target decisions; it does not permit fabricated evaluations.

## Version 3 requirements and freshness

`contract_type` defaults to `inference`; use `managed_agent` for BMA, with `execution_environment` (`none`, `aws_bedrock_agentcore`, `self_hosted`) and `mcp_transport` (`gateway`, `stdio`, `direct_http`). See managed-agents.md. BMA candidates remain VERIFY until exact model/profile support is established. Inference model IDs never establish BMA compatibility.

Use `cache.ttl_minutes` for desired prefix reuse duration, distinct from `max_retention_minutes` as a deletion constraint. Bedrock explicit caching currently documents 30 minutes; direct OpenAI 12-hour caching is not target evidence. `completion_window_hours` records a required discounted background window; its Bedrock mapping remains VERIFY.

Record `effective_retention_mode` and `retention_configuration_source` (project, account, model_default, unknown) separately from configured `retention_mode`. An inherited configuration is unresolved until checked in its Region. `provider_data_share` is legacy and current modes do not share prompt/output content with model providers. PSP is a separate preview enrollment/storage program; use `private_safety_processing` (unknown, not_enrolled, enrolled, customer_storage_required), never a new retention enum. Enrollment and successful inference do not prove customer storage. GPT-6 Cyber remains excluded.

`text_watermarking` is optional and off by default. Request `x-openai-watermark: true` exactly once, lowercase. Responses and Runtime Converse/Invoke are documented; Chat Completions is not. GovCloud and GPT-6 Astra/GPT-6.1 Sol Ultrafast are excluded. Confirm the complete combination.

Runtime web search is documented by AWS for Responses with US/global profiles from us-east-1/us-east-2/us-west-2, but OpenAI's Bedrock guide still says Mantle-only. Preserve VERIFY and both sources. Search/Fetch remains in the source Region while inference follows the profile. `external_web_access` defaults true and requires a separate IAM permission. HTTP 200 and citations do not prove Fetch succeeded; inspect CloudTrail. Set false explicitly for index/cache-only access.

Runtime projects are commercial preview. The Projects guide describes all APIs, while current cards and Responses docs still say default-only: retain VERIFY. Runtime and Mantle project IDs are distinct. Converse uses the body `projectIdentifier`, not the header. A request cannot combine a custom project with an application inference profile.

Version 3 outputs retain `recorded_status` and `evidence_confidence`. An expired review or source changes a provider claim to VERIFY, including old NO claims; hard user/policy exclusions and direct contradictions still block. Version 2 snapshots keep the previous evaluation behavior for reproducible historical reports. New requirements require v3. Promotion never rewrites pinned historical snapshots.
