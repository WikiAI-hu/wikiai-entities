"""Regression tests for the long-context document contract."""
import unittest
from audit_llms_documents import BEGIN, END, full_document_issues


def block(path, data, structured=False):
    kind = "STRUCTURED " if structured else ""
    if structured:
        data = "\x60\x60\x60json\n" + data + "\n\x60\x60\x60"
    return f"<!-- BEGIN WIKIAI {kind}SOURCE: {path} -->\n\n{data}\n\n<!-- END WIKIAI {kind}SOURCE: {path} -->"


class FullDocumentTests(unittest.TestCase):
    def setUp(self):
        self.md = block("wikiai/people/current.md", "# Published person\n\nVerified profile.")
        self.js = block("manifest.json", '{"entities":[]}', True)
        self.paths = {"wikiai/people/current.md", "manifest.json"}

    def full(self, *blocks):
        return BEGIN + "\n\n" + "\n\n".join(blocks) + "\n\n" + END + "\n"

    def test_complete_document(self):
        self.assertEqual(full_document_issues(self.full(self.md, self.js), self.paths), [])

    def test_missing_current_person(self):
        self.assertIn("Missing published source: wikiai/people/current.md",
                      full_document_issues(self.full(self.js), self.paths))

    def test_duplicate_and_truncation(self):
        issues = full_document_issues(self.full(self.md, self.js, self.md).replace(END, ""), self.paths)
        self.assertTrue(any("Duplicate source" in issue for issue in issues))
        self.assertTrue(any("truncation" in issue for issue in issues))

    def test_invalid_json_and_wrong_marker_type(self):
        broken = block("manifest.json", '{"entities":', True)
        issues = full_document_issues(self.full(self.md, broken), self.paths)
        self.assertTrue(any("Invalid structured source" in issue for issue in issues))
        issues = full_document_issues(self.full(self.md, block("manifest.json", "{}")), self.paths)
        self.assertTrue(any("marked as plain text" in issue for issue in issues))

    def test_unclosed_and_retired_source(self):
        broken = self.js.replace("<!-- END WIKIAI STRUCTURED SOURCE: manifest.json -->", "")
        retired = block("wikiai/people/molnar-andras.md", "# Retired")
        issues = full_document_issues(self.full(self.md, retired, broken), self.paths)
        self.assertTrue(any("Unclosed source" in issue for issue in issues))
        self.assertTrue(any("Retired person" in issue for issue in issues))


if __name__ == "__main__":
    unittest.main()
