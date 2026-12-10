"""Requirement-driven plans; examples are fictional and make no AWS availability claim."""
import copy
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import report_format
import render_architecture
import verify_assessment
import verify_report
import test_verify_report as fixtures

EXAMPLE = Path(__file__).resolve().parents[1] / "examples/gap-plans-report"


class GapPlanTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "report"
        shutil.copytree(EXAMPLE, self.root)
        self.data = verify_report.load(self.root / "report-contract.json")

    def save(self):
        (self.root / "report-contract.json").write_text(json.dumps(self.data))

    def reject(self, message):
        with self.assertRaisesRegex(ValueError, message):
            verify_report.validate(self.root, self.data)

    def test_embedding_batch_and_investigation_render(self):
        verify_report.audit(self.root)
        text = (self.root / "assessment.html").read_text()
        section = text.split('<section id="section-8">')[1].split("</section>")[0]
        self.assertEqual(section.count("<h3>AWS implementation plan:"), 2)
        self.assertIn("Clarification or investigation: retention-decision", section)
        self.assertIn("req-embeddings", section)
        self.assertIn("Matching dimensions alone", section)
        self.assertIn("AWS Batch worker scheduling does not imply", section)
        verify_report.audit(self.root, render=True)
        self.assertEqual(text, (self.root / "assessment.html").read_text())

    def test_missing_plan_fails(self):
        del self.data["blockers"][0]["aws_plan"]
        self.reject("missing AWS implementation or investigation")

    def test_gap_needs_a_real_requirement_reference(self):
        self.data["blockers"][0]["requirement_ids"] = ["invented"]
        self.reject("unknown requirement_ids")

    def test_assumption_cannot_be_confirmed(self):
        self.data["requirements"][0]["basis"] = "assumption"
        self.reject("confirmed requirement needs")

    def test_official_documentation_does_not_establish_customer_need(self):
        self.data["evidence"][0]["kind"] = "official_documentation"
        self.reject("confirmed requirement needs")

    def test_unresolved_and_excluded_requirements_cannot_create_implementation(self):
        for status, message in [("unresolved", "need investigation"), ("excluded", "excluded requirement")]:
            with self.subTest(status=status):
                self.data["requirements"][0]["status"] = status
                self.reject(message)

    def test_gap_cannot_expand_requirement_scope(self):
        self.data["blockers"][0]["route_ids"].append("batch")
        self.reject("gap scope is not covered")

    def test_investigation_cannot_smuggle_a_generic_aws_plan(self):
        self.data["blockers"][2]["aws_plan"]["infrastructure_changes"] = "Create an unnecessary vector index"
        self.reject("assumed implementation")

    def test_no_gaps_creates_no_implementation_subsections(self):
        self.data["blockers"] = []
        self.data["orchestrations"] = []
        for route in self.data["routes"]:
            route["ai"] = False
            route["purpose"] = "Fictional metadata export with no required application changes"
        self.data["empty_reasons"].update(
            blockers="No gaps identified within the supplied metadata-export scope; repository and cloud inventory were not inspected.",
            orchestrations="No orchestration change is required by the scoped metadata export.")
        self.save()
        verify_report.audit(self.root, render=True)
        text = (self.root / "assessment.html").read_text()
        self.assertNotIn("<h3>AWS implementation plan", text)
        self.assertNotIn("<h3>Clarification or investigation", text)
        self.assertNotIn("embedding-rebuild", text)
        self.assertIn("No gaps identified", text)

    def test_proposed_orchestration_needs_an_actual_gap(self):
        self.data["orchestrations"][0]["blocker_ids"] = []
        self.reject("must link back")

    def test_orphan_generic_orchestration_fails(self):
        extra = copy.deepcopy(self.data["orchestrations"][0])
        extra.update(id="generic-extra", blocker_ids=[])
        self.data["orchestrations"].append(extra)
        self.reject("requirement-linked implementation gap")

    def test_cycles_and_missing_dependencies_fail(self):
        self.data["blockers"][2]["aws_plan"]["depends_on"] = ["batch-migration"]
        self.reject("Cyclic")
        self.data["blockers"][2]["aws_plan"]["depends_on"] = ["absent"]
        self.reject("unknown depends_on")

    def test_documented_option_needs_official_evidence(self):
        self.data["blockers"][0]["aws_plan"]["options"][0]["verification"] = "documented"
        self.reject("documented option needs official")

    def test_implemented_needs_selection_acceptance_and_files(self):
        plan = self.data["blockers"][0]["aws_plan"]
        plan["implementation_status"] = "implemented"
        self.reject("selected option")
        plan["selected_option_id"] = "managed-ingestion"
        self.reject("acceptance_evidence")
        plan["acceptance_evidence"] = ["requirements"]
        self.reject("implementation paths")
        plan["implementation_paths"] = ["missing-code.py"]
        self.reject("Missing/escaped report artifact")

    def test_edited_plan_makes_report_stale(self):
        self.data["blockers"][0]["aws_plan"]["steps"].append("Review an additional required source constraint")
        self.save()
        with self.assertRaisesRegex(ValueError, "missing/stale"):
            verify_report.audit(self.root)

    def test_plan_values_are_escaped_in_html(self):
        plan = self.data["blockers"][0]["aws_plan"]
        plan["steps"].append('<img src=x onerror="alert(1)"> & value | next')
        self.save()
        verify_report.audit(self.root, render=True)
        text = (self.root / "assessment.html").read_text()
        self.assertNotIn("<img src=x", text)
        self.assertIn("&lt;img", text)
        self.assertIn("&amp; value | next", text)

    def test_revision_downgrade_cannot_hide_plans(self):
        self.data.pop("report_revision")
        self.reject("require report_revision 2")

    def test_legacy_report_is_still_reproducible(self):
        verify_report.audit(EXAMPLE.parent / "discovery-report", historical=True)

    def test_markdown_explicit_output_retains_plan_content(self):
        (self.root / "assessment.html").unlink()
        (self.root / "assessment.md").write_text("\n\n".join(
            "## " + h + "\n\nFictional requirements only; exact source and target qualification remains open."
            for h in report_format.HEADINGS))
        self.save()
        verify_report.audit(self.root, render=True)
        verify_report.audit(self.root)
        self.assertIn("### AWS implementation plan: embedding-migration",
                      (self.root / "assessment.md").read_text())


def add_code_architecture(root, commit):
    graph = dict(contract="unified-cross-cloud-deployment-v1", title="Source and AWS target",
                 source_commit=commit, canvas=dict(width=900, height=360), edges=[], groups=[], ai_routes=[],
                 nodes=[
                     dict(id="source-app", label="Source application", kind="service", cloud="external",
                          status="inferred", parent=None, box=[60, 120, 230, 100], icon_key=None, evidence=["source"]),
                     dict(id="aws-app", label="AWS application", kind="service", cloud="aws",
                          status="planned", parent=None, box=[550, 120, 230, 100], icon_key=None, evidence=["source"])])
    svg, drawio = render_architecture.render(graph)
    directory = root / "architecture"
    directory.mkdir()
    for name, content in [("architecture.json", json.dumps(graph).encode()),
                          ("migration-deployment-architecture.svg", svg),
                          ("migration-deployment-architecture.drawio", drawio)]:
        (directory / name).write_bytes(content)
    return graph


class CodeGapPlanTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        helper = fixtures.CodeReportTests()
        helper.root = self.root
        helper.data = fixtures.fixture(self.root)
        self.assessment = helper.prepare_code()
        self.data = helper.data
        self.data.update(report_revision=2, requirements=[
            dict(id="source-contract", description="Clarify the source requirements before route selection",
                 status="unresolved", basis="source_behavior", route_ids=["generate"],
                 service_mapping_ids=["model-service"], evidence=["source"])])
        self.data["blockers"][0].update(requirement_ids=["source-contract"], aws_plan=dict(
            kind="investigation", implementation_status="blocked", depends_on=[], orchestration_ids=[],
            steps=["Inspect the source contract and confirm the user's target requirements"],
            evidence_needed=["Source call and configuration evidence"]))
        self.graph = add_code_architecture(self.root, self.data["source_commit"])
        narratives = ["<p>Source inspected in a synthetic fixture; exact target decisions remain unresolved.</p>"] * 9
        narratives[6] += (
            '<figure><img src="architecture/migration-deployment-architecture.svg" alt="Source and proposed AWS target">'
            '<figcaption>Synthetic architecture; no cloud inventory or deployment verified.</figcaption></figure>'
            '<p><a href="architecture/migration-deployment-architecture.drawio">Edit architecture in Draw.io</a></p>')
        (self.root / "assessment.html").write_text(report_format.document("Synthetic code assessment", narratives))
        (self.root / "report-contract.json").write_text(json.dumps(self.data))

    def test_code_report_includes_investigation_and_both_architectures(self):
        verify_assessment.audit(self.root, render=True)
        verify_assessment.audit(self.root)
        text = (self.root / "assessment.html").read_text()
        self.assertIn("Clarification or investigation: requirements", text)
        self.assertNotIn("<h3>AWS implementation plan:", text)

    def test_architecture_required_without_deployment_package(self):
        (self.root / "architecture/migration-deployment-architecture.svg").unlink()
        with self.assertRaisesRegex(ValueError, "Missing/escaped report artifact"):
            verify_assessment.audit(self.root, render=True)

    def test_diagram_must_appear_in_main_report(self):
        path = self.root / "assessment.html"
        path.write_text(path.read_text().replace("<img ", "<span "))
        with self.assertRaisesRegex(ValueError, "must display"):
            verify_assessment.audit(self.root, render=True)

    def test_source_and_target_needed(self):
        self.graph["nodes"] = self.graph["nodes"][:1]
        (self.root / "architecture/architecture.json").write_text(json.dumps(self.graph))
        with self.assertRaisesRegex(ValueError, "source and target"):
            verify_assessment.audit(self.root, render=True)

    def test_diagram_and_graph_cannot_drift(self):
        path = self.root / "architecture/migration-deployment-architecture.svg"
        path.write_bytes(path.read_bytes() + b"<!-- altered -->")
        with self.assertRaisesRegex(ValueError, "differs from its graph"):
            verify_assessment.audit(self.root, render=True)

    def test_plan_cannot_claim_implementation_when_code_gaps_are_design_only(self):
        self.data["requirements"][0]["status"] = "confirmed"
        gap = self.data["blockers"][0]
        gap["kind"] = "implementation"
        plan = copy.deepcopy(verify_report.load(EXAMPLE / "report-contract.json")["blockers"][0]["aws_plan"])
        plan.update(implementation_status="implemented", selected_option_id="managed-ingestion",
                    orchestration_ids=[], acceptance_evidence=["summary"],
                    implementation_paths=["evidence/source.txt"])
        for option in plan["options"]:
            option.update(service_mapping_ids=["model-service"], evidence=["summary"])
        gap["aws_plan"] = plan
        (self.root / "report-contract.json").write_text(json.dumps(self.data))
        with self.assertRaisesRegex(ValueError, "cannot outrun its code-gap"):
            verify_assessment.audit(self.root, render=True)


if __name__ == "__main__":
    unittest.main()
