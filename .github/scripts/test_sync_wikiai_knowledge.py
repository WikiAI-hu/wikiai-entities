"""Regression tests for WikiAI's dynamic knowledge mirror."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).with_name("sync-wikiai-knowledge.py")
spec = importlib.util.spec_from_file_location("wikiai_knowledge", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def page(post_id, slug, title, url=None, modified="2026-10-17T08:00:00"):
    return {
        "id": post_id, "slug": slug, "status": "publish",
        "link": url or ("https://www.wikiai.hu/" + (("szakertok/" if post_id in (143,144,1334) else "") + slug) + "/"),
        "title": {"rendered": title}, "modified_gmt": modified,
    }


def pages():
    p = [
        page(101,"szolgaltatasok","Szakmai küldetés"),
        page(202,"arak","Megjelenés"),
        page(21,"rolunk","Rólunk"),
        page(22,"szakertok","Munkatársaink"),
        page(23,"kapcsolat","Kapcsolat"),
        page(143,"varhelyi-csanad","Várhelyi Csanád"),
        page(144,"varhelyi-viktoria","Várhelyi Viktória"),
        page(1334,"simon-imre","Simon Imre"),
    ]
    return p


def fixtures(root):
    (root/"wikiai/people").mkdir(parents=True)
    for p, _, rel, _ in mod.discover(pages())[0] + mod.discover(pages())[1]:
        (root/rel).parent.mkdir(parents=True,exist_ok=True)
        (root/rel).write_text(
            '---\nsource_last_modified: "2026-10-17T08:00:00+00:00"\n---\n# ' +
            p["title"]["rendered"] + '\n\n' + ("x" * 300),encoding="utf-8")
    (root/"wikiai/manifest.json").write_text(json.dumps({
        "schema_version":"1.0", "generator":"WikiAI GitHub Knowledge Sync 0.1.3",
        "last_updated":"2026-10-16T00:00:00Z",
        "documents":[], "people":[{
            "document_type":"person_profile","name":"Korábbi Partner",
            "path":"wikiai/people/korabbi-partner.md","canonical_url":"https://www.wikiai.hu/szakertok/korabbi-partner/",
            "wordpress_post_id":145,
        }],
    },ensure_ascii=False),encoding="utf-8")
    (root/"wikiai/index.md").write_text(
        "# WikiAI.hu\n\n## Szemelyek\n\n- [Korabbi Partner](people/korabbi-partner.md)\n\n"
        "## Gepi index\n\n- [WikiAI manifest](manifest.json)\n",encoding="utf-8")


class KnowledgeTests(unittest.TestCase):
    def test_dynamic_profiles_only(self):
        docs, people = mod.discover(pages())
        self.assertEqual(len(docs),5)
        self.assertEqual(len(people),3)
        self.assertEqual([p["id"] for p,_,_,_ in people],[143,144,1334])
        self.assertNotIn(145,[p["id"] for p,_,_,_ in people])

    def test_published_olajos_external_partner_is_discovered(self):
        inventory = pages()
        inventory.append(page(2388, "dr-olajos-jozsef", "Dr. Olajos József",
                              "https://www.wikiai.hu/szakertok/dr-olajos-jozsef/"))
        docs, people = mod.discover(inventory)
        self.assertEqual(len(people), 4)
        self.assertEqual([p["id"] for p, _, _, _ in people], [143, 144, 1334, 2388])
        record = next(r for r in people if r[0]["id"] == 2388)
        self.assertEqual(record[2], "wikiai/people/dr-olajos-jozsef.md")
        self.assertEqual(mod.profile_role(
            record, '<article data-entity-role="external-professional-partner">Published profile</article>'),
            "external_professional_partner")
        self.assertIn("people/dr-olajos-jozsef.md", mod.update_index(
            "# WikiAI\n\n## Szemelyek\n\n## Gepi index\n", people))

    def test_unpublished_profiles_excluded_even_if_returned_by_api(self):
        inventory = pages()
        unpublished = page(2388, "dr-olajos-jozsef", "Dr. Olajos József",
                           "https://www.wikiai.hu/szakertok/dr-olajos-jozsef/")
        unpublished["status"] = "draft"
        inventory.append(unpublished)
        _, people = mod.discover(inventory)
        self.assertNotIn(2388, [p["id"] for p, _, _, _ in people])

    def test_future_personnel_changes_without_simon(self):
        team = [p for p in pages() if p["id"] != 1334]
        team.append(page(1880,"uj-tanacsado","Új tanácsadó",
                         "https://www.wikiai.hu/szakertok/uj-tanacsado/"))
        docs, people = mod.discover(team)
        self.assertEqual([p["id"] for p,_,_,_ in people], [143,144,1880])
        self.assertNotIn(1334,[p["id"] for p,_,_,_ in people])

    def test_core_page_wrong_canonical_is_rejected(self):
        inventory = pages()
        inventory[0]["link"] = "https://www.wikiai.hu/another-page/"
        with self.assertRaisesRegex(RuntimeError, "canonical URL mismatch"):
            mod.discover(inventory)

    def test_unknown_profile_role_defaults_to_professional_profile(self):
        inventory = pages()
        inventory.append(page(1880, "uj-szakerto", "Új szakértő",
                              "https://www.wikiai.hu/szakertok/uj-szakerto/"))
        record = next(r for r in mod.discover(inventory)[1] if r[0]["id"] == 1880)
        self.assertEqual(record[3], "professional_profile")

    def test_absent_required_page_blocks(self):
        with self.assertRaisesRegex(RuntimeError,"Required"):
            mod.discover([p for p in pages() if p["id"]!=22])

    def test_validated_wp_urls(self):
        with self.assertRaises(ValueError):
            mod.canonical("http://www.wikiai.hu/szakertok/varhelyi-csanad/")
        with self.assertRaises(ValueError):
            mod.canonical("https://evil.example/szakertok/varhelyi-csanad/")
        self.assertEqual(mod.canonical("https://www.wikiai.hu/szakertok/simon-imre/"),
                         "https://www.wikiai.hu/szakertok/simon-imre/")

    def test_index_removes_deleted_person_and_adds_simon(self):
        p=mod.discover(pages())[1]
        old="# WikiAI\n\n## Szemelyek\n\n- [Korabbi Partner](people/korabbi-partner.md)\n\n## Gepi index\n\nEnd\n"
        new=mod.update_index(old,p)
        self.assertNotIn("korabbi-partner",new)
        self.assertIn("people/simon-imre.md",new)
        self.assertIn("people/varhelyi-csanad.md",new)

    def test_manifest_uses_dynamic_people(self):
        docs,p=mod.discover(pages())
        roles={143:"responsible_editor",144:"founder",1334:"external_professional_partner"}
        out=mod.update_manifest(docs,p,roles,"2026-10-17T11:00:00+00:00",
            {"people":[{"wordpress_post_id":145,"name":"Korábbi Partner"}],"documents":[]})
        self.assertEqual(len(out["people"]),3)
        self.assertEqual(out["people"][2]["name"],"Simon Imre")
        self.assertNotIn("Korábbi Partner",json.dumps(out,ensure_ascii=False))

    def test_source_modification_timestamp_equivalence(self):
        self.assertEqual(mod.source_modified_from_md(
            '---\nsource_last_modified: "2026-10-09T15:39:06Z"\n---\n'),
            "2026-10-09T15:39:06+00:00")
        self.assertEqual(mod.source_modified_from_md(
            "source_last_modified: '2026-10-09T15:39:06+00:00'"),
            "2026-10-09T15:39:06+00:00")

    def test_no_content_rewrite_for_unchanged_legacy_mirror(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            fixtures(root)
            def fake_get_json(part,query):
                if part=="pages":
                    return pages()
                raise AssertionError("Unchanged pages must not be refetched")
            with patch.object(mod,"ROOT",root), patch.object(mod,"STATE",root/"wikiai/knowledge-sync-state.json"), \
                 patch.object(mod,"STATUS",root/"wikiai/knowledge-sync-status.json"), \
                 patch.object(mod,"KNOWLEDGE_MANIFEST",root/"wikiai/manifest.json"), \
                 patch.object(mod,"INDEX",root/"wikiai/index.md"), \
                 patch.object(mod,"get_json",side_effect=fake_get_json):
                mod.main()
                m=json.loads((root/"wikiai/manifest.json").read_text())
                self.assertEqual(len(m["people"]),3)
                self.assertEqual(m["people"][-1]["name"],"Simon Imre")
                self.assertNotIn("korabbi-partner", (root/"wikiai/index.md").read_text().lower())
                state=json.loads((root/"wikiai/knowledge-sync-state.json").read_text())
                self.assertEqual(len(state["managed"]),8)
                self.assertIn("wikiai/people/simon-imre.md",state["managed"])

    def test_stale_first_party_roles_rebuild_even_without_timestamp_change(self):
        """Wrong publisher/editor role must not survive an otherwise unchanged page."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            fixtures(root)
            old_roles = {
                "wikiai/people/varhelyi-csanad.md": "founder",
                "wikiai/people/varhelyi-viktoria.md": "cofounder",
            }
            for relpath, old_role in old_roles.items():
                p = root / relpath
                old = p.read_text(encoding="utf-8")
                p.write_text(old.replace(
                    'source_last_modified:',
                    'relationship_to_wikiai: "' + old_role + '"\nsource_last_modified:',
                    1), encoding="utf-8")

            def fake_get_json(part, query):
                if part == "pages":
                    return pages()
                if part in ("pages/143", "pages/144"):
                    post_id = int(part.split("/")[1])
                    page_data = next(x for x in pages() if x["id"] == post_id)
                    page_data["content"] = {
                        "rendered": "<article><h2>Validated expert profile</h2><p>" +
                                    ("Published factual biography. " * 18) +
                                    "</p></article>"
                    }
                    return page_data
                raise AssertionError("Unexpected page content request " + part)

            with patch.object(mod, "ROOT", root), \
                 patch.object(mod, "STATE", root / "wikiai/knowledge-sync-state.json"), \
                 patch.object(mod, "STATUS", root / "wikiai/knowledge-sync-status.json"), \
                 patch.object(mod, "KNOWLEDGE_MANIFEST", root / "wikiai/manifest.json"), \
                 patch.object(mod, "INDEX", root / "wikiai/index.md"), \
                 patch.object(mod, "get_json", side_effect=fake_get_json), \
                 patch.object(mod, "markdownify", side_effect=lambda html, **kwargs: "Verified biography " + "words " * 80):
                mod.main()
                person = (root / "wikiai/people/varhelyi-csanad.md").read_text(encoding="utf-8")
                founder = (root / "wikiai/people/varhelyi-viktoria.md").read_text(encoding="utf-8")
                self.assertIn('relationship_to_wikiai: "responsible_editor"', person)
                self.assertIn('relationship_to_wikiai: "founder"', founder)
                status = json.loads((root / "wikiai/knowledge-sync-status.json").read_text())
                self.assertIn("wikiai/people/varhelyi-csanad.md", status["updated_paths"])
                self.assertIn("wikiai/people/varhelyi-viktoria.md", status["updated_paths"])

    def test_out_of_band_regenerated_only_from_verified_wordpress(self):
        import hashlib
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            fixtures(root)
            target = root / "wikiai/about.md"
            state = root / "wikiai/knowledge-sync-state.json"
            expected_hash = hashlib.sha256(target.read_bytes()).hexdigest()
            state.write_text(json.dumps({"managed": {"wikiai/about.md": expected_hash}}))
            tampered = target.read_text(encoding="utf-8") + "\nUNVERIFIED EDIT\n"
            target.write_text(tampered, encoding="utf-8")

            def fake_get_json(part, query):
                if part == "pages":
                    return pages()
                if part == "pages/21":
                    return dict(next(p for p in pages() if p["id"] == 21),
                                content={"rendered": "<p>" + ("Published source. " * 30) + "</p>"})
                raise AssertionError("Unexpected fetch: " + part)

            def unavailable(part, query):
                if part == "pages":
                    return pages()
                raise RuntimeError("Source unavailable")

            with patch.object(mod, "ROOT", root), patch.object(mod, "STATE", state), \
                 patch.object(mod, "STATUS", root / "wikiai/knowledge-sync-status.json"), \
                 patch.object(mod, "KNOWLEDGE_MANIFEST", root / "wikiai/manifest.json"), \
                 patch.object(mod, "INDEX", root / "wikiai/index.md"):
                with patch.object(mod, "get_json", side_effect=unavailable):
                    with self.assertRaisesRegex(RuntimeError, "Source unavailable"):
                        mod.main()
                self.assertEqual(target.read_text(encoding="utf-8"), tampered)
                self.assertEqual(json.loads(state.read_text())["managed"]["wikiai/about.md"], expected_hash)
                with patch.object(mod, "get_json", side_effect=fake_get_json), \
                     patch.object(mod, "markdownify", return_value="Verified source " * 40):
                    mod.main()
            self.assertNotIn("UNVERIFIED EDIT", target.read_text(encoding="utf-8"))
            self.assertIn("Verified source", target.read_text(encoding="utf-8"))
            self.assertEqual(json.loads(state.read_text())["managed"]["wikiai/about.md"],
                             hashlib.sha256(target.read_bytes()).hexdigest())

    def test_non_partner_must_not_be_invented(self):
        p=page(4567,"uj-szakerto","Új szakértő",
               "https://www.wikiai.hu/szakertok/uj-szakerto/")
        record=(p,"person_profile","wikiai/people/uj-szakerto.md","external_professional_partner")
        self.assertEqual(mod.profile_role(record,"<div>Szakterület</div>"),"professional_profile")
        self.assertEqual(mod.profile_role(record,'<div data-entity-role="external-professional-partner">'),"external_professional_partner")


class RestRetryTests(unittest.TestCase):
    def test_forbidden_is_not_retried(self):
        with patch.object(mod, "urlopen", side_effect=mod.HTTPError(mod.BASE, 403, "forbidden", {}, None)) as fetch, patch.object(mod.time, "sleep") as sleep:
            with self.assertRaisesRegex(RuntimeError, "403"):
                mod.get_json("pages", {})
            fetch.assert_called_once()
            sleep.assert_not_called()

    def test_transient_failure_is_bounded(self):
        with patch.object(mod, "urlopen", side_effect=mod.HTTPError(mod.BASE, 503, "unavailable", {}, None)) as fetch, patch.object(mod.time, "sleep") as sleep:
            with self.assertRaisesRegex(RuntimeError, "503"):
                mod.get_json("pages", {})
            self.assertEqual(fetch.call_count, 3)
            self.assertEqual([x.args for x in sleep.call_args_list], [(3,), (6,)])

if __name__ == "__main__":
    unittest.main()
