

# Amazon Bedrock Managed Agents for OpenAI (BMA) (preview)

Amazon Bedrock Managed Agents for OpenAI (BMA) helps you build applications that run stateful agents with OpenAI models on Amazon Bedrock. You define an agent, create a session with a specified model, and send messages. BMA runs the agent loop, calls the model on Amazon Bedrock, and keeps the conversation. If needed, commands and local tools run in an optional execution environment in your own AWS account or on a machine you control.

Use BMA for work that takes many steps, such as investigating a codebase, processing documents, reviewing contracts, or generating files. A session keeps its conversation across messages. Skills give an agent reusable instructions, Model Context Protocol (MCP) servers give it more tools, and subagents let it split independent work.

The API follows OpenAI's Agents API, with every path under `/openai/v1/`. You sign requests with AWS Signature Version 4 (SigV4) using [AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) (IAM) role credentials. You don't need an OpenAI API key.

**Note**  
**Preview** BMA is in preview and is subject to change. This guide covers BMA on the Amazon Bedrock endpoint. If you used BMA on the `bedrock-mantle` endpoint, see [Migrate from the bedrock-mantle endpoint](bedrock-managed-agents-openai-migrate.md).

**Note**  
**Terms of use** The OpenAI models and the Codex agent harness that BMA runs are third-party content provided by OpenAI. Your use of them is subject to the same terms that apply to your use of OpenAI models on Amazon Bedrock.

**Topics**
+ [Core concepts](#bedrock-managed-agents-openai-core-concepts)
+ [How it works](#bedrock-managed-agents-openai-how-it-works)
+ [Where each part runs](#bedrock-managed-agents-openai-where-each-part-runs)
+ [Choose an execution environment](#bedrock-managed-agents-openai-choose-an-execution-environment)
+ [When to use BMA](#bedrock-managed-agents-openai-when-to-use-bma)
+ [Supported Regions and endpoints](#bedrock-managed-agents-openai-supported-regions-and-endpoints)
+ [Next steps](#bedrock-managed-agents-openai-next-steps)
+ [Charges](#bedrock-managed-agents-openai-charges)
+ [Get started](bedrock-managed-agents-openai-get-started.md)
+ [Build agents](bedrock-managed-agents-openai-build-agents.md)
+ [Secure and migrate](bedrock-managed-agents-openai-secure-migrate.md)
+ [Reference](bedrock-managed-agents-openai-reference.md)

## Core concepts
<a name="bedrock-managed-agents-openai-core-concepts"></a>

The following table describes the core concepts in BMA.


| Concept | What it is | 
| --- | --- | 
| Agent (saved agent) | A stored configuration: model, instructions, reasoning effort, output format (such as structured JSON output) and verbosity, tools, subagent settings, and optionally the IAM role its sessions run as. Reference it from a session with `agent_id`. You can also define an agent inline when you create a session. A session copies its agent's configuration when it's created. | 
| Session | A stateful conversation with an agent. A session names a model (directly or through its agent), an execution environment, and a session role. | 
| Turn | The work done in response to a message: reasoning, tool calls, and output. | 
| Execution environment | Where commands, files, and STDIO MCP servers run: an Amazon Bedrock AgentCore Runtime in your account, a self-hosted machine, or none (conversation only). | 
| Exec server | The `codex exec-server` process that connects an execution environment to BMA. It connects out to the service and accepts no inbound connections from it. | 
| Items and events | Items are the durable record of a session (messages, reasoning summaries, command executions, MCP calls). Events stream progress as work happens. | 
| Session role | An IAM role in your account that BMA assumes. It calls the model and your AgentCore Gateways and Runtimes, and reads images you send as `s3://` URLs. | 
| Subagent | An agent that a session's agent starts to work on an independent task in parallel, with its own context. | 

## How it works
<a name="bedrock-managed-agents-openai-how-it-works"></a>

1. **Define an agent.** Save an agent with `POST /openai/v1/agents`, or define it inline when you create the session.

1. **Choose an environment.** Use an AgentCore Runtime that runs the exec server, a self-hosted machine where you start the exec server, or no environment.

1. **Create a session.** Name the agent and the environment. The session runs as the agent's role, unless you name a different one in `role_arn`.

1. **Send messages and stream results.** Each message starts a turn. The agent works through the task, running tools as it goes. You can follow its progress live on the session's event stream, and its results are stored as items you can read at any time.

1. **Steer or cancel.** A message you send while a turn is running is delivered to that turn. A cancel event stops the current turn.

**What happens during a turn**

1. On AgentCore Runtime, BMA assumes your session role and activates the session's Runtime session. Self-hosted, your exec server is already connected.

1. BMA calls the OpenAI model on Amazon Bedrock as your session role.

1. Commands and STDIO MCP tools run in your execution environment, which returns the results. Gateway MCP tools are called on your AgentCore Gateway as your session role.

1. Events stream to you as work happens, and items record the durable output.

1. The turn ends with a completed, failed, or cancelled event.

## Where each part runs
<a name="bedrock-managed-agents-openai-where-each-part-runs"></a>

The following table shows where each part of BMA runs and what limits it.


| Part | Where it runs | What limits it | 
| --- | --- | --- | 
| API and agent loop | Amazon Bedrock, operated by AWS | The caller's IAM permissions and the agent's configuration | 
| Session history (items and events) | Amazon Bedrock, until you delete the session | IAM permissions on the session | 
| Model inference | Amazon Bedrock, called as your session role | The session role's permissions and model access in the Region | 
| Commands and files | Your execution environment: AgentCore Runtime or a self-hosted machine | The credentials, files, and network the exec server can reach | 
| STDIO MCP tools | Your execution environment | What you install in the image or on the machine, and `allowed_tools` | 
| Gateway MCP tools | Your AgentCore Gateway and its targets, called as your session role | `bedrock-agentcore:InvokeGateway` on the session role and the gateway's own authorization | 
| Skills | Files in your execution environment | What you put in the image, on the machine, or on a mounted file system | 

BMA reaches your account only through your session role. Your exec server connects out to the service over TLS. Deleting a session does not delete files that your agent wrote to your own [Amazon Simple Storage Service](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) (Amazon S3) buckets, repositories, or machines.

## Choose an execution environment
<a name="bedrock-managed-agents-openai-choose-an-execution-environment"></a>

The following table compares the three execution environments.


|  | None | AgentCore Runtime | Self-hosted | 
| --- | --- | --- | --- | 
| `environment.type` | `none` | `aws_bedrock_agentcore` | `self_hosted` | 
| Where tools run | No commands. Gateway MCP tools only | A container per session on an AgentCore Runtime in your account | An exec server you start, on a machine or container you run | 
| What you operate | Nothing | The Runtime, its image in Amazon ECR, and its execution role | The machine, its hardening and network, and an exec server per session | 
| Lifecycle | Not applicable | BMA activates the Runtime session on the first message and cleans it up when you delete the session | You start and stop the exec server | 
| Choose it when | You need conversation, structured output, images, or Gateway tools only | You want an isolated container per session without running hosts | Your tools or files exist only on a particular machine | 

**Important**  
Commands that the model runs can read the files, reach the network, and use the credentials available to the exec server. A malicious or buggy command could use that access to exfiltrate files or credentials, or to reach other systems on the network. Limit what the execution environment can reach. For more information, see [Security and IAM](bedrock-managed-agents-openai-security.md).

## When to use BMA
<a name="bedrock-managed-agents-openai-when-to-use-bma"></a>
+ **Long-running, multi-step tasks** that make many tool calls over minutes or hours.
+ **Tools and data that must stay in your AWS account.** Inference, session state, and execution stay in AWS, and commands run in your environment with your files.
+ **IAM instead of API keys.** Requests are authorized with IAM and SigV4 and recorded in AWS CloudTrail.
+ **No agent loop to build.** BMA runs the loop, calls the model, compacts long context, and keeps the conversation.
+ **Migrating from OpenAI's Agents API.** The paths and request bodies follow OpenAI's API. See [How BMA differs from OpenAI's Agents API](bedrock-managed-agents-openai-differences.md).

## Supported Regions and endpoints
<a name="bedrock-managed-agents-openai-supported-regions-and-endpoints"></a>

BMA is available in the AWS Regions in the following table, which also lists each Region's API base URL. Sign requests with that Region and the signing service `bedrock`.


| AWS Region | Region code | API base URL | 
| --- | --- | --- | 
| Asia Pacific (Mumbai) | ap-south-1 | `https://bedrock.ap-south-1.amazonaws.com/openai/v1` | 
| US East (N. Virginia) | us-east-1 | `https://bedrock.us-east-1.amazonaws.com/openai/v1` | 
| US East (Ohio) | us-east-2 | `https://bedrock.us-east-2.amazonaws.com/openai/v1` | 
| US West (Oregon) | us-west-2 | `https://bedrock.us-west-2.amazonaws.com/openai/v1` | 

## Next steps
<a name="bedrock-managed-agents-openai-next-steps"></a>

1. [Set up permissions and prerequisites](bedrock-managed-agents-openai-prerequisites.md).

1. [Run your first agents](bedrock-managed-agents-openai-first-agents.md).

1. Download the examples and try one ([Reference examples](bedrock-managed-agents-openai-examples.md)). For more resources, see the [BMA repository on GitHub](https://github.com/openai-on-aws/bedrock-managed-agents).

1. Build your own agents with saved agents, sessions, inputs and outputs, tools and skills, and subagents.

## Charges
<a name="bedrock-managed-agents-openai-charges"></a>

**Important**  
There's no additional charge for BMA during the preview. You pay for the OpenAI model inference your agents use, at Amazon Bedrock pricing. You also pay for the AWS resources your application uses, at those services' pricing. These include AgentCore Runtime, Amazon ECR, Amazon S3, Amazon CloudWatch Logs, and networking. The s3-files example creates a network address translation (NAT) gateway, which is billed by the hour while the stack exists. Pricing is subject to change at general availability. For details, see [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) and [Amazon Bedrock AgentCore pricing](https://aws.amazon.com/bedrock/agentcore/pricing/), and [clean up when you finish](bedrock-managed-agents-openai-cleanup.md).