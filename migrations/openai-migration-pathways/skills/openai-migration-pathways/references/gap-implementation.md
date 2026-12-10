# Requirement-linked AWS gap plans

Use this contract for every new full discovery or code report. Set
`report_revision: 2` in `report-contract.json`; retain contract `migration-report-v1`
and the nine main sections. Reports without this field use the legacy revision-1
rules. Do not downgrade a new report to avoid the applicability checks.

## Include only relevant work

Identify requirements from the user's stated needs or inspected source behavior.
Do not add embeddings, batch jobs, retrieval, agents, queues or other migration
work merely because an AWS service could provide it. Official documentation
establishes service behavior, not a customer's need for that behavior.

For each identified gap, link its requirement IDs and evidence. A confirmed
requirement can justify an AWS implementation plan. An unanswered requirement or
an assumption calls for a clarification/investigation task, not an assumed AWS
implementation. Unqualified service options may be compared for an established
gap, but must remain unverified until the exact service, model, API and Region
are checked. Keep conflicts and account-access checks visible. If no applicable
AWS approach is established, record an investigation or a required user decision;
do not invent an implementation or silently relax a mandatory requirement.

If no gaps are identified, state that within the assessed scope and explain
coverage limits in `empty_reasons.blockers`. Leave `blockers` empty; the renderer
will not create implementation subsections. Missing information does not prove
there are no gaps. No general remediation checklist belongs in the report.

## Where the detail appears

- Section 2: requirement applicability and supporting evidence.
- Section 5: relevant existing/proposed orchestration flows.
- Section 6: the AWS service mapping referenced by each option.
- Section 7: source and target architecture for code assessments.
- Section 8: the central register followed by a plan for each actual gap, or an
  investigation task when clarification is needed.
- Section 9: acceptance checks, readiness and next actions.

Reuse stable IDs across sections. A shared orchestration can address several
gaps; each linked plan references it rather than repeating its control flow.
Keep the original native incompatibility visible when proposing a workaround.
A proposed solution does not establish acceptance, implementation or resolution.

## Requirement records

Revision 2 adds a `requirements` array. Each record has:

| Field | Meaning |
| --- | --- |
| `id`, `description` | Stable ID and the actual requirement |
| `status` | `confirmed`, `unresolved`, or `excluded` |
| `basis` | `user_requirement`, `source_behavior`, or `assumption` |
| `route_ids`, `service_mapping_ids` | Existing affected IDs; at least one list is nonempty |
| `evidence` | Existing evidence IDs supporting the requirement |

Confirmed user requirements need `user_description` evidence. Confirmed source
behavior needs `repository` evidence in code-assessment mode. Assumptions cannot
be confirmed. Empty requirements need `empty_reasons.requirements`; do not invent
records to satisfy the validator.

Each blocker gains nonempty `requirement_ids` and an `aws_plan` object. Its
affected routes/services must be covered by those requirements. Excluded
requirements cannot justify a gap.

## AWS implementation plan

Use `kind: implementation` only when all linked requirements are confirmed and
the gap is not `missing_information`. Reuse the blocker's finding, impact,
owner, resolution, required tests and evidence; do not duplicate them in the plan.

| Plan field | Required content |
| --- | --- |
| `implementation_status` | `design_only`, `implemented`, `verified`, or `blocked` |
| `options` | Applicable AWS approaches, using the option fields below |
| `selected_option_id` | Recommended option ID, or null when the decision remains open |
| `selection_reason` | Rationale, tradeoffs and remaining decision criteria |
| `steps` | Ordered, concrete implementation actions |
| `application_changes` | Required adapters, interfaces and affected code; cite inspected paths in code mode |
| `infrastructure_changes` | Resources and configuration needed for the selected approach |
| `data_changes` | Migration, transformation, reconciliation and deletion work |
| `permissions` | Relevant identity and data-access controls |
| `operations` | Monitoring, job/state ownership and operational responsibilities |
| `failure_handling` | Retries, partial failures, cancellation and recovery |
| `cost_and_effort` | Evidence-backed estimate, or missing inputs and how to estimate |
| `cutover`, `rollback` | Acceptance gate, transition and recovery; state real limitations |
| `depends_on` | Other gap IDs; no self-reference or cycles |
| `orchestration_ids` | Relevant section-5 IDs, or an empty list when none is needed |

For a genuinely inapplicable implementation area, explain why rather than
inventing work. Do not fill these fields with generic best practices.

Each option has `id`, `approach`, nonempty `aws_services`,
`service_mapping_ids` within the gap, `tradeoffs`, `verification`
(`documented` or `unverified`), `verification_notes`, and `evidence`.
Documented options need official-documentation evidence; save retrieval/review
dates in that evidence and recheck decisive support under the plugin's freshness
policy. Unverified candidates must not be presented as available, accepted or
working. Do not assume model or feature support from a service name.

Proposed orchestration must link back to requirement-linked implementation gaps.
Existing flows need source evidence but do not require a fabricated gap.

Implemented/verified plans require a selected option, `acceptance_evidence`
and nonempty existing `implementation_paths`. Verified plans additionally need
a documented option and `validation_evidence` that includes evidence of kind
`validation`. Linked orchestration must have reached the same implementation
level, and a code report's linked feature gaps must support the same status.
Recorded evidence is a consistency check, not proof of genuine approval
or successful execution; review its contents.

## Clarification or investigation

Use `kind: investigation`, with `implementation_status: blocked` or `design_only`,
ordered `steps`, nonempty `evidence_needed`, `depends_on` and `orchestration_ids`
(normally empty). Reuse the blocker's owner and acceptance criteria.

Do not supply AWS options, a selected option or implementation-detail fields.
Ask for the missing requirement or collect the needed source/service evidence.
An implemented proposal is not a substitute for answering the unresolved question.

## Conditional examples

These examples are prompts for analysis only when the assessed workload reveals
the corresponding gap. They are not mandatory report sections or verified
service recommendations.

**Embedding/index migration:** establish the source and target embedding model,
version, preprocessing, dimensions, normalization, distance metric and chunking.
Decide whether vectors can be reused; equal dimensions alone do not establish
compatible vector spaces. If rebuilding is necessary, plan extraction,
chunking, embedding, resumable index loading and incremental changes/deletions.
Preserve document/chunk IDs, metadata and ACLs. Keep document and query embeddings
compatible. Compare applicable managed ingestion with an application pipeline
and a qualified vector store, then test retrieval quality, citations, isolation,
reconciliation and rollback. Do not assume source vectors or documents are
exportable. Estimate cost/time from corpus size and measured pilot throughput.

**Batch migration:** establish the source API's submission, status, cancellation,
item IDs, formats, partial failures and deadline contract. Compare Bedrock batch
inference only where the exact model/API/Region supports it with an orchestrated
worker alternative, such as Step Functions and AWS Batch/ECS workers. AWS Batch
is compute scheduling; it does not establish native model batch support,
discounts or completion guarantees. Cover input/output manifests, idempotent
publication, quotas, bounded retries, reconciliation, retention and rollback.

The fictional [gap-plan example](../../../examples/gap-plans-report/assessment.html)
shows two actual requirement-linked plans and one unanswered requirement.
