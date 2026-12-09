

# Amazon Bedrock abuse detection

You are responsible for your (and your end users') data input into, and content generated using, Amazon Bedrock. As part of providing the Service, Amazon Bedrock may use automated abuse detection mechanisms to detect activity that violates our, or third-party model providers', terms of service or use policies. In certain limited circumstances described below, we may also store or review model inputs or outputs. Amazon Bedrock uses a zero operator access (ZOA) data security model, subject to the model-specific abuse and CSAM detection detailed below.

## Model-specific abuse detection
<a name="abuse-detection-model-specific"></a>

For abuse detection purposes related to the following models, we will store inputs and outputs as follows:
+ For all OpenAI models other than GPT OSS Safeguard 120B, GPT OSS Safeguard 20B, gpt-oss-120b, and gpt-oss-20b, classifier-flagged traffic will be retained for up to 30 days for automated offline abuse detection. Eligible customers may request full ZDR through their AWS account team.

  The following exception applies:
  + GPT-6 Cyber requires data retention. OpenAI requires that Amazon Bedrock keep the inputs and outputs that it retains from this model for 30 days. For more information about storing them in your own Amazon S3 bucket, see the public preview of [Private Safety Processing (PSP) for OpenAI models](openai-private-safety-processing.md).
+ For Anthropic Claude Fable 5, Claude Fable 5.1, and Claude Fable 5.2, Amazon Bedrock retains all traffic for up to 30 days for automated offline abuse detection. Classifier-flagged traffic will be subject to potential human review performed by AWS. For more information, see [Automated review and human review](automated-review-human-review.md).
  + If your account is enrolled in Anthropic Enterprise Frontier Safeguards (EFS) or Anthropic Enterprise Data Controls (EDC), see the public preview of [Enterprise Frontier Safeguards (EFS) and Enterprise Data Controls (EDC) for Anthropic models](anthropic-efs-enterprise-data-controls.md).

Retained inputs and outputs are stored and processed by AWS and are not shared with third-party model providers. For more information on data retention and related controls, see [Data retention](data-retention.md).

## Child sexual abuse material ("CSAM")
<a name="abuse-detection-csam"></a>

To help stop the dissemination of child sexual abuse material ("CSAM"), Amazon Bedrock uses automated abuse detection mechanisms to detect apparent CSAM. If Amazon Bedrock detects apparent CSAM in your image inputs or outputs, Amazon Bedrock may block the request and return a `ValidationException` (HTTP 400) error in the API response. Amazon Bedrock may store and review the flagged input or output exclusively to determine if it is CSAM and may also file a report with the National Center for Missing and Exploited Children (NCMEC) or a relevant authority. You might be required by applicable laws to take additional actions, and you are responsible for those actions.

## General information
<a name="abuse-detection-general"></a>

If an abuse detection mechanism identifies potential violations, we may request information about your use of Amazon Bedrock and compliance with relevant terms and policies. These requests are sent to the email address associated with your AWS account, so ensure that your account contact information is current and monitored. AWS may suspend your access to any model or Amazon Bedrock if you fail to comply with applicable terms or policies or are non-responsive.

Contact your AWS account team or AWS Support if you have additional questions.