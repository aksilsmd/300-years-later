"""Unit tests for status-aware STUDIO_STATE evidence validation."""
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parents[2] / "tools"
sys.path.insert(0, str(TOOLS_DIR))
from validate_state import evidence_error  # noqa: E402


class EvidencePolicyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def touch(self, relative):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# execution evidence\n", encoding="utf-8")
        return relative

    def test_invalid_reports(self):
        real = self.touch("docs/qa/actual.md")
        (self.root / "docs/qa/empty.md").touch()
        for path in (str(self.root / real), self.touch("docs/qa/README.md"),
                     "docs/qa/empty.md", "docs/qa/../../" + self.touch("other.md")):
            with self.subTest(path=path):
                self.assertIsNotNone(evidence_error("tested", path, self.root))

    def test_symlink_cannot_substitute_for_report(self):
        target = self.root / self.touch("docs/qa/source.md")
        link = target.with_name("alias.md")
        try:
            link.symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.assertIsNotNone(evidence_error("tested", "docs/qa/alias.md", self.root))

    def test_test_source_cannot_prove_tested(self):
        self.assertIn("execution report", evidence_error("tested", self.touch("tests/web/test_landing.py"), self.root))

    def test_workflow_cannot_prove_tested(self):
        self.assertIn("execution report", evidence_error("tested", self.touch(".github/workflows/ci.yml"), self.root))

    def test_qa_report_can_prove_tested(self):
        self.assertIsNone(evidence_error("tested", self.touch("docs/qa/landing-test-run.md"), self.root))

    def test_validated_requires_qa_markdown(self):
        self.assertIn("validation report", evidence_error("validated", self.touch("docs/runs/validation.md"), self.root))

    def test_specification_can_reference_design_document(self):
        self.assertIsNone(evidence_error("specified", self.touch("docs/design/spec.md"), self.root))


if __name__ == "__main__":
    unittest.main()
