"""Regression tests for the pre-publication knowledge guard."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("guard", Path(__file__).with_name("validate-wikiai-knowledge.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "wikiai/people").mkdir(parents=True)
        self.docs = [{"path": p, "wordpress_post_id": i, "canonical_url": "https://www.wikiai.hu" + u}
                     for p, (i, u) in mod.CORE.items()]
        self.person = {"path": "wikiai/people/example.md", "wordpress_post_id": 999,
                       "canonical_url": "https://www.wikiai.hu/szakertok/example/",
                       "relationship_to_wikiai": "professional_profile"}
        self.manifest = {"documents": self.docs, "people": [self.person]}
        for entry in self.docs + [self.person]:
            body = ('---\nstatus: "published"\nsource_post_id: ' + str(entry["wordpress_post_id"]) +
                    '\ncanonical_url: "' + entry["canonical_url"] + '"\n')
            if "relationship_to_wikiai" in entry:
                body += 'relationship_to_wikiai: "professional_profile"\n'
            body += '---\n\nElsődleges mobil: 70 226 4545\nMásodlagos mobil: 70 778 4012\n'
            (self.root / entry["path"]).write_text(body, encoding="utf-8")
        (self.root / "wikiai/index.md").write_text("- [Example](people/example.md)\n", encoding="utf-8")
        self.save_manifest()

    def save_manifest(self):
        (self.root / "wikiai/manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_valid(self):
        mod.validate(self.root)

    def test_incomplete(self):
        self.docs.pop()
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "incomplete"):
            mod.validate(self.root)

    def test_id_mismatch(self):
        self.person["wordpress_post_id"] = 998
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "source ID mismatch"):
            mod.validate(self.root)

    def test_canonical_mismatch(self):
        self.person["canonical_url"] = "https://www.wikiai.hu/szakertok/another/"
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "path/URL mismatch"):
            mod.validate(self.root)

    def test_role_mismatch(self):
        self.person["relationship_to_wikiai"] = "founder"
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "role mismatch"):
            mod.validate(self.root)

    def test_phone_priority(self):
        path = self.root / "wikiai/contact.md"
        path.write_text(path.read_text(encoding="utf-8").replace("Elsődleges mobil", "Másodlagos mobil"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "phone priority"):
            mod.validate(self.root)

    def test_missing_index_link(self):
        (self.root / "wikiai/index.md").write_text("# Empty\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing published person"):
            mod.validate(self.root)


if __name__ == "__main__":
    unittest.main()
