

# Data retention

## Overview
<a name="data-retention-overview"></a>

Amazon Bedrock gives you explicit control over whether the prompts and outputs from your inference requests are retained. You can configure data retention in a given AWS Region at the account level or project level, and the setting is enforced consistently across the Messages, Chat Completions, and Responses APIs, and the InvokeModel and Converse APIs on the bedrock-runtime endpoint. The setting is per-Region: it governs every request in the Region where you set it and does not propagate to other Regions. A Region you have not configured remains at `inherit` and falls back to each model's default.

Choose the mode that matches your policy. If your policy prohibits retention, choose `none`. If you accept each model's standard retention, choose `default`. To use models that require AWS automated review or human review, choose `aws_review`. Your retention mode and your trusted access program enrollment are separate, and changing one doesn't change the other. Some programs change where Amazon Bedrock stores retained inputs and outputs and who reviews them, so read the program's page before you enroll.

Your data retention configuration is yours to manage. If your account in a specific Region or project is configured for zero data retention (`data_retention_mode: none`) and you invoke a model that requires retention, Amazon Bedrock will block the request and return an error — you always control your retention policy.

**Important**  
There is no data retention change to Claude models released before Claude Fable 5. We are committed to ensuring you are in full control over when and with whom your data is retained and shared. For a full list of models requiring data retention, see [Amazon Bedrock abuse detection](abuse-detection.html).

## Data retention modes
<a name="data-retention-modes"></a>

Data retention is controlled by a **mode** rather than a simple on or off toggle.

Amazon Bedrock does not share your content with model providers for any current mode.


| **Mode** | **Behavior** | 
| --- | --- | 
| none | Zero data retention. No request or response data is written to durable storage by AWS or shared with the model provider. On the Responses API, store defaults to false and store=true is rejected. Background mode is not available. Chat Completions and Messages requests are never retained. | 
| default | Default means the data retention policy of the model applies. There is no change to previous model retention behavior. Actual retention depends on the model — consult the model's terms for specifics. AWS may retain the data for safety and abuse-prevention purposes. The model provider does not receive it. On the Responses API, `store` defaults to `true` and may be set to either value. This applies to every model, including models that your account can use with ZDR.Setting `store=false` does not guarantee zero data retention. Some models may still retain data for safety review even when `store=false` — in this case, data is retained but is not retrievable by the customer through `GET /v1/responses/{id}`. If you require guaranteed zero retention, set `data_retention_mode` to `none`. | 
| aws\_review | This mode allows your inputs and outputs to be retained for automated or human review by AWS, unless a trusted access program changes who reviews them. Review is carried out by AWS within the AWS boundary — the model provider does not review your content, and your inputs and outputs are not shared with the provider. Some model providers require Amazon to conduct human review as a condition of access to their models, and this mode is required for access to those models. If a model does not require human review, AWS will not review your content.<br />For more information, see [Automated review and human review](automated-review-human-review.md). | 
| `provider_data_share`<br />**(legacy)** | **This mode is legacy, and Amazon Bedrock does not share your content with model providers today.** Setting this mode does not cause your inputs or outputs to be shared with a model provider. New configurations should use `aws_review`.<br />**If you are already set to `provider_data_share`, you do not need to change anything** — it sits above `aws_review` in the ordering below, so it continues to satisfy every model that requires human review. | 
| inherit | No opinion at this scope — defer to a broader scope. This is the default for new accounts and projects. | 

**Human review: `aws_review` and legacy `provider_data_share`**  
Some model providers require that inputs and outputs be available for human review as a condition of access to their models. Two modes grant that permission, differing in who performs the review and in whether your content leaves AWS. `aws_review` is the current mechanism; `provider_data_share` is legacy.  


| **Mode** | **Who reviews your content** | **Does your content leave AWS?** | 
| --- | --- | --- | 
| aws\_review | AWS, unless a trusted access program changes it. For example, Anthropic EFS uses customer review. | No | 
| provider\_data\_share (legacy) | No one — provider review is not supported today | No | 
AWS reviews content only for models whose provider requires human review. Sharing content with model providers is not supported today, so `provider_data_share` grants a permission that is not exercised — use `aws_review` instead. To learn how Amazon Bedrock reviews your inputs and outputs, who reviews them, and what information the model provider receives, see [Automated review and human review](automated-review-human-review.md).

## How modes are ordered
<a name="data-retention-mode-ordering"></a>

Retention modes form an ordered scale, from least to most permissive:

```
none  <  default  <  aws_review  <  provider_data_share
```

A model is available to you when your effective mode is at or above the mode that model requires. A more permissive setting subsumes a less permissive one: if you have authorized AWS to share your content with the model provider, you have also authorized AWS to review it itself.

`inherit` is not part of this ordering — it expresses no opinion at its scope and defers to a broader one. See [How your retention mode is determined](#data-retention-resolution).

**Existing `provider_data_share` configurations keep working**  
If your account or project is already set to `provider_data_share`, you do not need to take any action to continue using models that require `aws_review`, including Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2. Because `provider_data_share` is the more permissive setting, it continues to satisfy those models' requirement.  
Moving from `provider_data_share` to `aws_review` is nonetheless worth doing where you can: it states the behavior that actually applies, since content sharing with model providers is not supported today.

Your mode sets the most retention that you allow. It doesn't cause Amazon Bedrock to retain inputs and outputs for a model that can process your requests without retention.

**Important**  
Configuring your account or project to `aws_review` does *not* mean all models will start retaining your content for review. Your configured mode sets what you allow — each model independently declares which modes it supports through `allowed_modes`. Most models currently do not require human review. The interaction works as follows:  
If a model's `allowed_modes` includes `none`, we won't persist anything.
If a model's `allowed_modes` includes `default` but not `none`, AWS retains the data — the model provider does not receive it.
If a model's `allowed_modes` includes `aws_review`, AWS retains the data and AWS may review it — the model provider does not receive it. AWS reviews content only for models whose provider requires human review.
If a model's minimum requirement is `aws_review`, the model is available only when your effective mode is `aws_review` or higher. If your effective mode is `none` or `default`, the model will appear as unavailable on the bedrock-mantle endpoint, and requests to it will return a `ValidationException` error on the bedrock-runtime endpoint.
Setting the legacy `provider_data_share` does not cause your content to be shared with a model provider — content sharing is not supported today.

## How your retention mode is determined
<a name="data-retention-resolution"></a>

Data retention is configured at two scopes, with the model's own default as the fallback:
+ **Project** (most specific) — set through `POST /v1/organization/projects/{project_id}` on the bedrock-mantle endpoint, or through `CreateProject` or `UpdateProject` for projects that you use with the bedrock-runtime endpoint
+ **Account** (at the Region level) — set through `PUT /v1/data_retention`
+ **Model default** (least specific, read-only) — the model's built-in default

The effective mode for any request is determined by taking the first scope whose value is not `inherit`:

```
effective mode = first non-inherit value of (project → account → model default)
```

For example, if your project is set to `inherit` and your account is set to `none`, the effective mode is `none` for all models invoked from that project.

## Configuring data retention
<a name="data-retention-configuration"></a>

### Set account-wide data retention in a specific Region
<a name="data-retention-set-account"></a>

```
curl -X PUT https://bedrock-mantle.us-east-1.api.aws/v1/data_retention \
  -H "x-api-key: $BEDROCK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "mode": "aws_review" }'
```

**Response:**

```json
{
  "mode": "aws_review",
  "updated_at": 1733529600
}
```

### Set project-level data retention
<a name="data-retention-set-project"></a>

You can set a data retention mode on a project. Unless the mode is `inherit`, it takes precedence over your account mode for requests that you send through the project. To create projects and send requests through them, see [Projects](projects.md).

For a project on the bedrock-mantle endpoint, set `data_retention` on the project.

```
curl https://bedrock-mantle.us-east-1.api.aws/v1/organization/projects/proj_abc123 \
  -H "x-api-key: $BEDROCK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "data_retention": { "mode": "aws_review" } }'
```

For a project on the bedrock-runtime endpoint, set `dataRetention` with `UpdateProject`, or when you create the project with `CreateProject`.

```bash
aws bedrock update-project \
    --project-identifier {{proj_abcdefghijklmnopqrst}} \
    --data-retention mode=aws_review
```

### Check your current configuration
<a name="data-retention-check-config"></a>

```
# Account level
curl https://bedrock-mantle.us-east-1.api.aws/v1/data_retention \
  -H "x-api-key: $BEDROCK_API_KEY"

# Project level
curl https://bedrock-mantle.us-east-1.api.aws/v1/organization/projects/proj_abc123 \
  -H "x-api-key: $BEDROCK_API_KEY"
```

To check your current configuration on a bedrock-runtime endpoint, use the Bedrock Control Plane API.

```
# Account level
curl https://bedrock.us-east-1.amazonaws.com/data-retention \
  -H "Authorization: Bearer $AWS_BEARER_TOKEN_BEDROCK"
```

To check a project that you use with the bedrock-runtime endpoint, run the following command. The `dataRetention` field in the response shows the project's mode.

```bash
aws bedrock get-project --project-identifier {{proj_abcdefghijklmnopqrst}}
```

### Check a model's effective mode and allowed modes
<a name="data-retention-check-model"></a>

```
curl https://bedrock-mantle.us-east-1.api.aws/v1/models/anthropic.claude-fable-5 \
  -H "x-api-key: $BEDROCK_API_KEY"
```

**Response:**

```json
{
  "id": "anthropic.claude-fable-5",
  "created": 1733443200,
  "owned_by": "system",
  "status": "available",
  "data_retention": {
    "mode": "aws_review",
    "source": "account",
    "allowed_modes": ["aws_review", "provider_data_share"]
  }
}
```

**Note**  
The Bedrock control plane does not expose a per-model retention signal.

## Model availability and data retention
<a name="data-retention-model-availability"></a>

Each model declares the retention modes that satisfy its requirement through `allowed_modes`, which lists every mode at or above the minimum the model needs. If your effective mode sits below what the model requires — see [How modes are ordered](#data-retention-mode-ordering) — the model will appear as `status: "unavailable"` in the models list on the bedrock-mantle endpoint, and requests to it on the bedrock-runtime endpoint will fail with a `ValidationException` error.

**Example 1:** Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2 require human review (`allowed_modes: ["aws_review", "provider_data_share"]`).

You must explicitly set your data retention mode to `aws_review`, or to the legacy `provider_data_share`, before you can invoke these models, including when your account is enrolled in Anthropic Enterprise Frontier Safeguards (EFS) or Anthropic Enterprise Data Controls (EDC). If your effective mode is `none` or `default`, or if you haven't set a mode, these models will be unavailable. If your account is approved for ZDR on the model, you can also use `none` or `default`.

By setting `aws_review`, you are explicitly instructing us to retain your inputs and outputs so that AWS can perform the human review the model provider requires as a condition of access. Your content is not shared with the model provider. If a trusted access program that you're enrolled in changes who reviews your inputs and outputs, the program's page describes it.

**Example 2:** GPT-6 Cyber requires data retention (`allowed_modes: ["default", "aws_review", "provider_data_share"]`). Zero data retention (ZDR) isn't available for GPT-6 Cyber. If your effective mode is `none`, the model is unavailable, even if your account is approved for ZDR on other OpenAI models. If your account is enrolled in OpenAI Private Safety Processing (PSP), set `default` for the projects or accounts that call the OpenAI models that PSP supports. If you already use `aws_review`, you can keep it. For more information, see [PSP for OpenAI models](openai-private-safety-processing.md).

**Note**  
At launch, there is no console UI for configuring data retention. Customers must use the API (see "Configuring data retention" above) or the Bedrock SDK.

**Response when a model is unavailable due to retention policy:**

```json
{
  "id": "anthropic.claude-fable-5",
  "created": 1733443200,
  "owned_by": "system",
  "status": "unavailable",
  "status_reason": "This model is not available under data retention mode 'default'.",
  "data_retention": {
    "mode": "default",
    "source": "account",
    "allowed_modes": ["aws_review", "provider_data_share"]
  }
}
```

### How to opt in for the bedrock-mantle endpoint
<a name="data-retention-opt-in"></a>

To enable Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2 for your account:

```
curl https://bedrock-mantle.us-east-1.api.aws/v1/data_retention \
  -H "x-api-key: $BEDROCK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "mode": "aws_review" }'
```

Or at the project level (if you want to limit human review to a specific project):

```
curl https://bedrock-mantle.us-east-1.api.aws/v1/organization/projects/proj_abc123 \
  -H "x-api-key: $BEDROCK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "data_retention": { "mode": "aws_review" } }'
```

**How to opt in for the bedrock-runtime endpoint using the Bedrock Control Plane API:**

```
curl -X PUT https://bedrock.us-east-1.amazonaws.com/data-retention \
  -H "Authorization: Bearer $AWS_BEARER_TOKEN_BEDROCK" \
  -H "Content-Type: application/json" \
  -d '{ "mode": "aws_review" }'
```

**Mixed-model projects**  
Setting a project to `aws_review` does not mean all model traffic in that project is retained for review. Each model's `allowed_modes` determines what actually happens to your data:  
A model whose `allowed_modes` is `["aws_review", "provider_data_share"]` (for example, Claude Fable 5)—human review is required, so data is retained within the AWS boundary and may be reviewed by AWS on any request. It is not shared with the model provider.
A model whose `allowed_modes` is `["none", "default", "aws_review", "provider_data_share"]` (for example, Claude Opus 4.8)—the model permits `none`, so data is not retained whatever mode you set. A more permissive account or project setting does not cause its content to be retained, reviewed, or shared.

## Zero data retention (ZDR) access
<a name="data-retention-zdr"></a>

Some models require data retention for safety and abuse-prevention purposes. If your organization requires zero data retention for compliance reasons and you need access to these models, contact your AWS account manager to discuss eligibility. ZDR access is evaluated on a per-account, per-model basis in coordination with the model provider.

Accounts approved for ZDR on a specific model will see `"none"` included in that model's `allowed_modes`.

**Anthropic Claude models**  
If you're eligible for Anthropic Enterprise Frontier Safeguards (EFS), you can get ZDR for certain Claude models that require data retention. If you enroll in EFS or Anthropic Enterprise Data Controls (EDC) without ZDR, or after your ZDR period ends, Amazon Bedrock retains your inputs and outputs for those models. The program's page describes where Amazon Bedrock stores them, for how long, and who reviews them. For more information, see [Enterprise Frontier Safeguards (EFS) and Enterprise Data Controls (EDC) for Anthropic models](anthropic-efs-enterprise-data-controls.md) and [Model-specific abuse detection](abuse-detection.md#abuse-detection-model-specific).

**OpenAI models**  
If your account is approved for ZDR on OpenAI models, those models keep ZDR when you enroll in OpenAI Private Safety Processing (PSP). Some OpenAI models, such as GPT-6 Cyber, require data retention, and ZDR isn't available for them. PSP lets you store their retained inputs and outputs in your own Amazon S3 bucket. If you enroll in PSP without ZDR approval, PSP applies to all of your OpenAI models in the enrolled scope, and Amazon Bedrock stores the inputs and outputs that it retains from those models under your PSP storage configuration. The program's page describes where Amazon Bedrock stores them, for how long, and who reviews them. For more information, see [PSP for OpenAI models](openai-private-safety-processing.md).

## Enforcing retention policy with IAM
<a name="data-retention-iam"></a>

You can enforce a data retention policy across your organization using IAM policies or Service Control Policies (SCPs). The write actions publish a `bedrock-mantle:DataRetentionMode` condition key that lets you restrict which modes can be set.

**Example SCP — require zero data retention across the organization:**

```json
{
    "Effect": "Deny",
    "Action": [
        "bedrock-mantle:PutAccountDataRetention",
        "bedrock-mantle:CreateProject",
        "bedrock-mantle:UpdateProject"
    ],
    "Resource": "*",
    "Condition": {
        "StringNotEquals": {
            "bedrock-mantle:DataRetentionMode": "none"
        }
    }
}
```

**Bedrock Control Plane:**

```json
{
    "Effect": "Deny",
    "Action": [
        "bedrock:PutAccountDataRetention",
        "bedrock:CreateProject",
        "bedrock:UpdateProject"
    ],
    "Resource": "*",
    "Condition": {
        "StringNotEquals": {
            "bedrock:DataRetentionMode": "none"
        }
    }
}
```

This prevents anyone in the organization from setting data retention to anything other than `none`, ensuring no inference data is ever retained. This policy also blocks models that require data retention, such as GPT-6 Cyber. To use them through a trusted access program such as OpenAI Private Safety Processing (PSP), add an exception for the accounts that you enroll. For an example, see [PSP for OpenAI models](openai-private-safety-processing.md).

**Example SCP — permit AWS retention but not human review:**

```json
{
    "Effect": "Deny",
    "Action": [
        "bedrock-mantle:PutAccountDataRetention",
        "bedrock-mantle:CreateProject",
        "bedrock-mantle:UpdateProject"
    ],
    "Resource": "*",
    "Condition": {
        "ForAnyValue:StringEquals": {
            "bedrock-mantle:DataRetentionMode": [
                "aws_review",
                "provider_data_share"
            ]
        }
    }
}
```

Use this when your organization accepts retention for abuse detection but cannot permit human review of its content. Models that require human review will appear as `status: "unavailable"` on the bedrock-mantle endpoint, and requests to them on the bedrock-runtime endpoint will fail with a `ValidationException` error.

The `bedrock-mantle:DataRetentionMode` and `bedrock:DataRetentionMode` condition keys control which mode can be set, not where Amazon Bedrock stores retained inputs and outputs. Include the project actions in your policies, because a project's mode takes precedence over your account mode.

## What data is retained and for how long
<a name="data-retention-what-is-retained"></a>

For models requiring `aws_review` (currently Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2): user prompts and completions are retained within the AWS boundary for up to 30 days and may be reviewed by AWS to meet the human review requirement the model provider imposes as a condition of access. Your content is not shared with the model provider. If your account is enrolled in EFS or EDC, the program's page describes where Amazon Bedrock stores your retained inputs and outputs and who reviews them.

For the legacy `provider_data_share` mode: Amazon Bedrock does not share your content with model providers today, so this mode results in the same handling as `aws_review` — retained within the AWS boundary for up to 30 days, and reviewed by AWS only where the model requires it.

For models under `default` mode: data may be retained for abuse detection purposes — see [Amazon Bedrock abuse detection](abuse-detection.html) for required retention details. If your account is enrolled in OpenAI Private Safety Processing (PSP), the program's page describes where Amazon Bedrock stores your retained inputs and outputs and who reviews them. For retention beyond abuse detection (for example, Responses API with `store=true`), consult the model's documentation and terms.

Separately from safety retention, APIs that store state, such as the Responses API, keep requests and responses when `store` is `true`, so that you can retrieve them or continue a conversation. A trusted access program that changes where retained content is stored, such as PSP, doesn't change where this data is stored.

See [the third-party model terms](https://aws.amazon.com/legal/bedrock/third-party-models/) on the AWS website for model-specific data handling details.

## Where retained inputs and outputs are stored
<a name="data-retention-storage-location"></a>

By default, Amazon Bedrock stores retained inputs and outputs in Amazon-managed storage. Some trusted access programs let you store them in your own Amazon S3 bucket instead. For details, see each program's page.

## IAM actions reference
<a name="data-retention-iam-reference"></a>


| **Route** | **IAM action** | 
| --- | --- | 
| GET /v1/models | bedrock-mantle:ListModels | 
| GET /v1/models/{model} | bedrock-mantle:GetModel | 
| GET /v1/data\_retention | bedrock-mantle:GetAccountDataRetention | 
| PUT /v1/data\_retention | bedrock-mantle:PutAccountDataRetention | 
| GET /v1/organization/projects/{project\_id} | bedrock-mantle:GetProject | 
| POST /v1/organization/projects/{project\_id} | bedrock-mantle:UpdateProject | 


| **Route** | **IAM action** | 
| --- | --- | 
| GET /data-retention | bedrock:GetAccountDataRetention | 
| PUT /data-retention | bedrock:PutAccountDataRetention | 
| PUT /v1/data\_retention/storage/{modelProvider} | bedrock:PutAccountDataRetentionStorage | 
| GET /v1/data\_retention/storage/{modelProvider} | bedrock:GetAccountDataRetentionStorage | 
| DELETE /v1/data\_retention/storage/{modelProvider} | bedrock:DeleteAccountDataRetentionStorage | 
| PUT /v1/data\_retention/organization-storage/{modelProvider} | bedrock:PutOrganizationDataRetentionStorage | 
| GET /v1/data\_retention/organization-storage/{modelProvider} | bedrock:GetOrganizationDataRetentionStorage | 
| DELETE /v1/data\_retention/organization-storage/{modelProvider} | bedrock:DeleteOrganizationDataRetentionStorage | 
| PUT /v1/projects/{projectIdentifier}/data\_retention/storage/{modelProvider} | bedrock:PutProjectDataRetentionStorage | 
| GET /v1/projects/{projectIdentifier}/data\_retention/storage/{modelProvider} | bedrock:GetProjectDataRetentionStorage | 
| DELETE /v1/projects/{projectIdentifier}/data\_retention/storage/{modelProvider} | bedrock:DeleteProjectDataRetentionStorage | 
| POST /projects | bedrock:CreateProject | 
| GET /projects/{projectIdentifier} | bedrock:GetProject | 
| POST /projects/{projectIdentifier} | bedrock:UpdateProject | 

`{modelProvider}` is `anthropic` for EFS and EDC, or `openai` for PSP. The IAM actions are the same for both providers.