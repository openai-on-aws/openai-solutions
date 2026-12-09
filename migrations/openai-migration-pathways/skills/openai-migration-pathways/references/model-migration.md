# Source models and API contract changes

Read current official source documentation alongside the AWS target evidence.
The direct OpenAI contract does not prove equivalent Bedrock behavior.

## GPT-6.2

The OAI-LATEST snapshot documents these direct API migration changes:

- Prefix edits, model downgrades and user/organization changes can discard reasoning
  items. Preserve prior messages, tool calls and reasoning items; evaluate quality
  and token use when an application edits earlier conversation history.
- Top-level `instructions` follows `input`. Put stable developer instructions first
  in `input` for prefix reuse; keep request-specific guidance in top-level instructions.
- Direct tool calling requires Responses. Chat Completions text availability does
  not establish tool parity. Check AWS-specific client-tool schemas separately.
- Replace `none`/`minimal` reasoning with `low`; the source guide recommends starting
  new integrations at `medium`. Remove unsupported `temperature`, `top_p`,
  `logprobs` and `top_logprobs` fields.
- Preserve encrypted reasoning for supported stateless/ZDR replay. Confirm target
  retention settings rather than equating `store=false` with ZDR.
- Two/eight-hour background completion windows and 12-hour prompt caching are
  separate requirements. Direct API support is not AWS support; GPT-6.2 has no Flex.

The registry records these as `source_contract.migration` with direct_openai scope.
The exact AWS card establishes cache TTL, schema streaming, Guardrails, endpoints,
profiles, tiers and prices. GPT-6.2 Sol documents streaming schema; Astra's Runtime
schema instructions cover non-streaming calls. Astra's Ultrafast promotional
multiplier changes on March 1, 2027; dated rows are not perpetual prices.

## Broader source discovery

Inspect SDK methods and actual payloads for Agents/session APIs, Decisions
(`input_json`, question batches), Live/realtime voice and delegation, image
generation including SVG/GIF, embeddings/retrieval, healthcare configurations,
Assistants and older audio models. Do not rely on model-name matching alone.
Record aliases, wrappers, environment-selected deployments and indirect calls.

The December source snapshots mention GPT-Live-1.1, GPT-Image-2.6 Sunburst/Flare,
Decisions GA, healthcare configurations, Agents automations and automatic review.
These are discovery inputs, not additions to the approved AWS target policy.
Classify each contract as a verified target route, an accepted redesign, a
substitution requiring a decision, or no verified target. Do not map voice or image
generation to text inference merely because the target model accepts image input.

Assistants is retired in the source deprecation documentation; upcoming audio
retirement dates need source-model-specific review. Cite the exact deprecation
entry and date rather than assigning a family-wide deadline.

Include behavioral tests for instruction placement, unchanged-prefix replay,
tool results/refusals, streaming, schema errors, quota/rate errors and cancellation.
Measure quality, latency and cost using representative workloads; names and rates
do not establish a model ranking.
