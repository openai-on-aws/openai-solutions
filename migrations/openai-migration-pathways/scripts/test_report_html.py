"""HTML is the primary report; preserve the existing contract and historical MD."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import deployment_portal
import report_format as fmt
import verify_assessment
import verify_report
from test_verify_report import fixture
from test_verify_assessment import fixture as code_fixture


class HTMLTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.data = fixture(self.root)
        self.path = self.root / "assessment.html"
        self.path.write_text(fmt.document("Discovery", [
            "<p>Source evidence is incomplete; confirm the application contract before selecting a route.</p>"
        ] * 9))

    def save(self):
        (self.root / "report-contract.json").write_text(json.dumps(self.data))

    def test_default_html_and_idempotent_tables(self):
        self.save()
        verify_report.audit(self.root, render=True)
        first = self.path.read_text()
        verify_report.audit(self.root, render=True)
        self.assertEqual(first, self.path.read_text())
        verify_report.audit(self.root)
        self.assertIn("<table>", first)
        self.assertNotIn("| --- |", first)
        self.assertEqual(len(fmt.sections(first)), 9)
        self.assertNotIn("report:scope", (self.root / "assessment.md").read_text())

    def test_html_code_assessment(self):
        data = code_fixture(self.root)
        (self.root / "assessment-contract.json").write_text(json.dumps(data))
        verify_assessment.audit(self.root, render=True)
        verify_assessment.audit(self.root)
        self.assertIn("assessment:models:begin", self.path.read_text())

    def test_untrusted_values_are_escaped_once(self):
        self.data["blockers"][0]["owner"] = '<img src=x onerror="alert(1)"> & A | B\nnext'
        self.save()
        verify_report.audit(self.root, render=True)
        value = self.path.read_text()
        self.assertIn("&lt;img", value)
        self.assertNotIn("<img", value)
        self.assertIn("&amp; A | B<br>next", value)
        self.assertNotIn("&amp;lt;", value)

    def test_missing_html_section_cannot_fall_back_to_md(self):
        self.save()
        self.path.write_text(self.path.read_text().replace(fmt.HEADINGS[0], "Omitted"))
        with self.assertRaisesRegex(ValueError, "Missing/duplicate"):
            verify_report.audit(self.root, render=True)

    def test_no_findings_or_link_only_rejected(self):
        self.save()
        for narrative in ["", "<p><a href='summary.txt'>Evidence</a></p>", "<!-- hidden comment -->"]:
            self.path.write_text(fmt.document("Empty", [narrative] * 9))
            with self.assertRaisesRegex(ValueError, "need findings"):
                verify_report.audit(self.root, render=True)

    def test_stale_table_rejected(self):
        self.save()
        verify_report.audit(self.root, render=True)
        self.data["blockers"][0]["owner"] = "Updated owner"
        self.save()
        with self.assertRaisesRegex(ValueError, "missing/stale"):
            verify_report.audit(self.root)

    def test_active_content_and_duplicate_markers_rejected(self):
        for injected in ['<script>alert(1)</script>', '<p onclick="alert(1)">Text</p>',
                         '<a href="javascript:alert(1)">Link</a>']:
            with self.assertRaises(ValueError):
                fmt.sections(fmt.document("Unsafe", [injected] * 9))
        self.save()
        verify_report.audit(self.root, render=True)
        self.path.write_text(self.path.read_text().replace("</main>", "<!-- report:scope:begin --></main>"))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            verify_report.audit(self.root)

    def test_export_preserves_html_instead_of_escaped_markdown(self):
        # Presentation-only fixture. Full package certification is not claimed.
        (self.root / "validation.json").write_text(json.dumps({"readiness":"source_only","blockers":["Build not run"]}))
        (self.root / "deployment").mkdir()
        (self.root / "deployment/target.json").write_text("{}")
        with tempfile.TemporaryDirectory() as parent:
            target=Path(parent)/"export"
            with patch.object(deployment_portal.verifier,"verify"):
                path=deployment_portal.export_page(self.root,target)
            output=path.read_text()
            self.assertIn("<h2>Decision",output)
            self.assertNotIn("<pre>",output)
            self.assertIn('href="deployment.html"',output)
            self.assertIn("Prepare AWS deployment",output)

    def test_export_preserves_architecture_assets(self):
        from test_gap_plans import add_code_architecture
        add_code_architecture(self.root, "a" * 40)
        (self.root / "validation.json").write_text(json.dumps({"readiness":"source_only","blockers":["Build not run"]}))
        (self.root / "deployment").mkdir()
        (self.root / "deployment/target.json").write_text("{}")
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "export"
            with patch.object(deployment_portal.verifier, "verify"):
                deployment_portal.export_page(self.root, target)
            for name in ("architecture.json", "migration-deployment-architecture.svg",
                         "migration-deployment-architecture.drawio"):
                self.assertEqual((target / "architecture" / name).read_bytes(),
                                 (self.root / "architecture" / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
