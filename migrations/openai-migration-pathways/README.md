# OpenAI Migration Pathways

A Codex plugin for planning migrations from Azure OpenAI or direct OpenAI integrations to Amazon Bedrock.

Start with requirements or a code repository. The plugin compares model and API options, identifies migration gaps, and produces an **HTML report** with recommendations, AWS service mappings and next steps. It can also prepare application changes and deployment source when requested.

## Get started

Follow the [installation guide](INSTALL.md), then start a new Codex chat and select the plugin or mention `$openai-migration-pathways`.

For local testing, follow the guide to build an `openai-solutions-dev` package. Direct repository installs and shared releases use `openai-solutions`; use the marketplace name supplied with your package.

Choose a starting point:

**Discovery — requirements without code**

> Use $openai-migration-pathways. Assess our Azure OpenAI document assistant for migration to Bedrock. We need US data residency, streaming, citations and strict JSON output. Generate a full HTML report. Do not inspect a repository.

**Code assessment — a repository or local folder**

> Use $openai-migration-pathways. Assess [repository URL or local path] for migration to AWS in us-east-1. Generate the full HTML report, including source and target architecture diagrams in section 7 and editable Draw.io files. Do not deploy.

**Implementation — after reviewing the assessment**

> Use $openai-migration-pathways. Prepare the application changes, AWS infrastructure source and validation plan from this assessment. Keep unresolved decisions visible. Do not deploy.

The plugin asks about missing requirements that affect its recommendations: models, features, processing locations, retention, acceptable application changes, performance and cost. Discovery and offline assessment need no cloud credentials; code assessment needs repository access.

## What you receive

Every full assessment includes an HTML report and supporting JSON records. Markdown is available when explicitly requested. The report has nine sections:

1. Decision and target-model recommendations.
2. Scope, evidence and execution provenance.
3. Workload and route inventory.
4. Source AI contracts.
5. Bedrock feature mapping and API migration — including **existing and proposed orchestration designs**.
6. Azure-to-AWS service mapping.
7. Unified architecture and data flows.
8. Deployment implementation and gaps — including the **central gap and blocker register**.
9. Validation, readiness and next actions.

Section 8 adds an AWS implementation plan only for gaps tied to confirmed requirements or inspected code. Unanswered requirements get investigation tasks; reports without identified gaps have no implementation subsections. Relevant orchestration designs remain in section 5. Code assessments add file references and implementation findings. Continue in the same chat to compare alternatives or work through a gap.

[View the requirement-linked gap-plan example](examples/gap-plans-report/assessment.html) or the [historical discovery report](examples/discovery-report/assessment.html).

## How it works

Codex gathers requirements and inspects supplied code. Python helpers compare each required model, endpoint, API, Region and routing combination against dated AWS and OpenAI evidence.

| Result | Meaning |
| --- | --- |
| YES | Documented compatibility |
| NO | Incompatible |
| VERIFY | Missing, conflicting or outdated evidence |
| ORCHESTRATED | Requires an accepted application workaround |

Validators check that the report agrees with its saved evidence and evaluations. Account access, model quality, performance and deployment readiness require separate verification.

## Plugin structure

The plugin lives in `migrations/openai-migration-pathways/` within the repository.

```text
openai-migration-pathways/
├── plugin.json       Plugin identity, version and metadata
├── .codex-plugin/    Compatibility manifest for Codex
├── skills/           Workflow instructions and report requirements
├── data/             Model capabilities and dated source evidence
├── scripts/          Evaluation, rendering, validation and packaging
├── assets/           Templates, workbook and application examples
├── examples/         Sample requirements and reports
└── docs/             Testing, maintenance and release guidance
```

Codex performs the analysis and writes the findings using [the skill instructions](skills/openai-migration-pathways/SKILL.md). These Python helpers support that work:

| Script | Purpose |
| --- | --- |
| [evaluate_routes.py](scripts/evaluate_routes.py) | Compare requirements against model and API capabilities |
| [report_format.py](scripts/report_format.py) | Create the HTML report structure |
| [verify_report.py](scripts/verify_report.py) | Render report tables and check consistency |
| [verify_assessment.py](scripts/verify_assessment.py) | Validate code-assessment coverage and findings |
| [render_architecture.py](scripts/render_architecture.py) | Generate synchronized SVG and Draw.io diagrams |
| [verify_package.py](scripts/verify_package.py) | Check deployment-package completeness and consistency |
| [package_plugin.py](scripts/package_plugin.py) | Build the installable plugin package |

## Current version

Last updated: December 9, 2026.

Version **0.5.0-rc.2** adds conditional AWS gap plans and requires source/target diagrams in code-assessment reports. It retains the twelve-model catalog, managed-agent preview evaluation and evidence reviewed on December 9, 2026. Historical reports remain readable.

[Release notes](docs/release-0.5.0-rc.2.md) · [Compatibility catalog](docs/compatibility-catalog.md) · [Test scenarios](docs/testing-scenarios.md) · [Evidence refresh](docs/refreshing-evidence.md) · [Publishing](docs/publishing.md)

## License

Original code: MIT-0. Original documentation: CC-BY-SA-4.0. Third-party artwork and provider documentation retain their own terms. See [LICENSING.md](LICENSING.md) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

Author: EB Khiyami (ekhiyami@amazon.com)
