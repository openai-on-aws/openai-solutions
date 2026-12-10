# 0.5.0-rc.2 — requirement-linked gap plans

New reports keep the nine main sections and use shared report revision 2.
Section 8 renders an AWS implementation plan only for a gap tied to confirmed
user requirements or inspected source behavior. Unanswered requirements receive
investigation tasks. Reports with no identified gaps explain scope limits and
contain no implementation-plan subsections.

Each implementation plan includes applicable AWS options, selection rationale,
ordered steps, code/infrastructure/data changes, permissions, operations,
failure handling, cost/effort assumptions, cutover, rollback, owner and status.
It reuses the gap's evidence and acceptance criteria and references relevant
service mappings and orchestration designs. Examples cover an actual embedding
migration requirement, an actual batch requirement and an unanswered retention
question. Example services remain unverified candidates.

Validators check requirement evidence, scope, plan coverage, option references,
orchestration links, dependencies and implementation/validation evidence.
They cannot prove source completeness, service availability or genuine approval.
Proposed AWS designs do not resolve native incompatibilities automatically.

Code assessments using the new report revision require a source/target graph,
matching SVG and Draw.io files, and a visible diagram plus editable link in
section 7, including reports without a deployment package. Offline report exports
preserve the architecture files.

Legacy shared reports and their rendering remain supported. The capability
registry remains `0.5.0-rc.1`; model facts, evidence review dates and the workbook
have not been refreshed by this report-focused release.
