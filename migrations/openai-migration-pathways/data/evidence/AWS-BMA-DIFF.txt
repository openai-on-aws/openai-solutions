

# How BMA differs from OpenAI's Agents API

BMA follows OpenAI's Agents API so that most clients can move over with few changes. Paths are under `/openai/v1/agents`, and request and response bodies use OpenAI's shapes. The main differences are authentication, where work runs, and which features are available.

## What is the same
<a name="bedrock-managed-agents-openai-differences-what-is-the-same"></a>
+ Session, event, and item operations, including streaming events over SSE and paging items.
+ Saved agents that store a model, instructions, tools, and settings, with per-session overrides.
+ Input messages with text and images, and structured output that follows a JSON schema.
+ Steering a running turn with another message, and cancelling a turn.
+ Subagents with a concurrency limit.
+ Skills from the execution environment, and MCP servers with `allowed_tools`.
+ Self-hosted execution through `codex exec-server`.
+ Built-in context compaction for long sessions.

## What is different
<a name="bedrock-managed-agents-openai-differences-what-is-different"></a>

The following table lists the differences between the OpenAI Agents API and BMA.


| Area | OpenAI Agents API | BMA | 
| --- | --- | --- | 
| Authentication | OpenAI API key | SigV4 with IAM role credentials | 
| Base URL | api.openai.com | `https://bedrock.<region>.amazonaws.com/openai/v1` | 
| Model IDs | OpenAI model names | Amazon Bedrock system (cross-Region) inference profile IDs, such as `us.openai.gpt-5.4` or `global.openai.gpt-5.4`. Application inference profile ARNs aren't supported. | 
| Who calls the model | OpenAI | Amazon Bedrock, as your session role (`role_arn`) | 
| Execution environments | OpenAI-hosted sandbox, self-hosted, or none | AgentCore Runtime in your account, self-hosted, or none | 
| Self-hosted authentication | Environment keys | The exec server signs with SigV4 using a role allowed to register and connect the environment | 
| Remote MCP servers | OpenAI connects to remote HTTP servers | Through an Amazon Bedrock AgentCore Gateway, named by its ARN in `connector_id` | 
| Web search | Built-in `web_search` tool | The managed Web Search Tool behind an AgentCore Gateway | 
| Image input | URLs and file IDs | `data:` URLs and `s3://` URLs (read as the session role) | 
| Session data | Retained by OpenAI | Stored in Amazon Bedrock in the Region until you delete the session | 
| Audit | OpenAI dashboard | AWS CloudTrail | 
| Validation | Unknown fields may be ignored; out-of-range `limit` values are clamped | Strict: an unknown field, unknown `type`, or out-of-range enum is a 400 that names the field. BMA rejects an out-of-range `limit` on items and subagents. | 
| Saved agents | Versioned reusable agents | Update is partial and delete is final. Sessions keep the configuration they copied at create. | 

## Not available in BMA
<a name="bedrock-managed-agents-openai-differences-not-available-in-bma"></a>

The following table lists OpenAI Agents API features that BMA doesn't support.


| Feature | Status | 
| --- | --- | 
| Function calling (custom tools run by your app) | Not available. Use MCP tools through an AgentCore Gateway or STDIO. | 
| Programmatic tool calling (code mode) | Not available | 
| Tool search, plugins | Not available | 
| Computer use, Artifact SDK | Not applicable. Execution runs in your AgentCore Runtime or self-hosted environment. | 
| Automatic review / tool approval | Not available | 
| Updating or archiving a session | Not available. Create a new session. | 
| Webhooks and session lifecycle events | Not available. Poll the session or stream events. | 
| Vaults and hosted sandbox features (pre-warming, snapshots, shared environments, file uploads) | Not applicable. Execution runs in your AgentCore Runtime or self-hosted environment. | 
| Scheduled automations | Not applicable. Use Amazon EventBridge Scheduler ([Common patterns](bedrock-managed-agents-openai-patterns.md)). | 
| Cross-session memory | Not available. Use your own data store. | 
| Idempotency keys | Not available. Check before you retry a create or send ([Run and manage sessions](bedrock-managed-agents-openai-sessions.md)). | 
| Turn-level history routes | Not available. Correlate with `turn_id` on items and events. | 
| Budget controls, 12-hour prompt caching | Not available | 
| Skills or file upload APIs | Not available. Skills are files in the execution environment. | 
| Document input (PDF or text files) | Not available. Text and images only. | 
| Items for a running turn | `GET /items` returns a turn's items after it finishes. Stream events to follow a running turn. | 