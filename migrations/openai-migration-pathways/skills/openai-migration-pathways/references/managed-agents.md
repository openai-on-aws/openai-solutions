# Managed-agent migrations

Use this reference for OpenAI Agents API sessions, saved agents, skills, subagents,
MCP, or an existing managed execution environment. Bedrock Managed Agents for
OpenAI (BMA) is a separate preview service, not Responses with a different model ID.
Read the pinned AWS-BMA, AWS-BMA-DIFF and OAI-BMA snapshots and recheck decisive facts.

## Compare three choices

Compare BMA preview, application-managed orchestration on AWS, and retaining the
source where required parity is unresolved. Record which choice the user accepts.
Do not remove native requirements from the original evaluation to make a redesign
pass. Use a separate requirements file for an accepted redesign.

Use `contract_type: managed_agent`, `endpoints: ["bedrock"]`, `apis: ["agents"]`.
The base URL is `https://bedrock.{region}.amazonaws.com/openai/v1`, signed with
SigV4 service `bedrock`. The documented service Regions are ap-south-1, us-east-1,
us-east-2 and us-west-2. System inference profile IDs are required; application
inference profile ARNs are unsupported. The evaluator exposes potential profiles
from the inference catalog but keeps their exact BMA qualification VERIFY.

## Map the complete contract

Record the caller role, session role, model/profile, session Region, actual inference
destinations, agent configuration, session/item/event lifecycle, SSE behavior,
steering, cancellation, compaction, tool permissions and retry semantics.

Keep three locations separate in section 7 of the report:

- AWS runs the API, agent loop and model inference.
- AWS retains session history in the session Region until the session is deleted.
- Commands/files/STDIO tools run in AgentCore Runtime in the customer's account,
  a self-hosted environment, or nowhere when `environment.type` is `none`.

The exec server connects outbound. No execution environment still allows Gateway
MCP tools. Deleting the session does not delete files written into S3, repositories
or customer machines. Zero retention and `store=false` cannot preserve this native
session-history contract.

## Tool and state gaps

Remote MCP uses an AgentCore Gateway ARN in `connector_id`; STDIO needs an execution
environment. Direct HTTP MCP is not a drop-in replacement. BMA does not support
application-executed custom functions, programmatic tools, tool search/plugins,
automatic tool approval, session update/archive, webhooks, scheduled automations,
cross-session memory, idempotency keys, budget controls, 12-hour prompt caching,
skill/file upload APIs or document inputs.

Describe EventBridge Scheduler, a customer data store, MCP adapters, polling and
retry reconciliation as proposed application designs where appropriate. Include
their state, IAM, failure handling, acceptance and tests in the central gap and
orchestration registers. Do not promise hosted Artifact SDK or computer sandbox
parity merely because an execution environment can run custom tools.

Preview has no additional BMA service charge; model inference and execution,
storage and network resources are billed. Account access, exact model support,
preview acceptance, security and end-to-end behavior remain separate checks.

## Acceptance tests

Test session create/send/reconnect/cancel/delete, unknown-field rejection, SSE
ordering, duplicate-create reconciliation, role boundaries, Gateway/STDIO
authorization, subagent limits, execution cleanup and external-file deletion.
Confirm state/inference/execution residency independently. No live tests are implied
by the bundled synthetic examples.
