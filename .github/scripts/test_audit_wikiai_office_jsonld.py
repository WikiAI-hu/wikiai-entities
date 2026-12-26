"""Regression tests for the first-party HFCM mirror."""
import importlib.util
import json
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("official", Path(__file__).with_name("audit-wikiai-office-jsonld.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def html(doc):
    return '<html><head><script type="application/ld+json">' + json.dumps(doc) + '</script></head><body></body></html>'


def office_graph(count):
    nodes = [
        {"@type": "Organization", "@id": mod.ORG, "name": "WikiAI.hu",
         "telephone": "+36702264545", "founder": {"@id": mod.FOUNDER},
         "location": {"@id": mod.PLACE}, "sameAs": sorted(mod.DIRECTORIES)},
        {"@type": "Place", "@id": mod.PLACE, "hasMap": mod.MAP,
         "address": {"streetAddress": "Déryné utca 3.", "postalCode": "4200",
                     "addressLocality": "Hajdúszoboszló", "addressCountry": "HU"}},
    ]
    nodes.extend({"@type": "Thing", "@id": mod.BASE + "/#fixture-" + str(i)} for i in range(count - 2))
    return {"@context": "https://schema.org", "@graph": nodes}


def profile_graph():
    path = "/szakertok/varhelyi-csanad/"
    canonical = mod.BASE + path
    person = canonical + "#person"
    nodes = [
        {"@type": "ProfilePage", "@id": canonical, "url": canonical,
         "mainEntity": {"@type": "Person", "@id": person,
                        "name": "Várhelyi Csanád", "url": "https://www.varhelyicsanad.hu/"}},
        {"@type": "Organization", "@id": mod.ORG, "name": "WikiAI.hu"},
        {"@type": "Organization", "@id": canonical + "#professional-service",
         "founder": {"@id": person}, "duns": "302346624", "iso6523Code": "0060:302346624"},
    ]
    nodes.extend({"@type": "Thing", "@id": canonical + "#fixture-" + str(i)} for i in range(30))
    return {"@context": "https://schema.org", "@graph": nodes}


class OfficialMirrorTests(unittest.TestCase):
    def test_legitimate_node_growth_is_valid(self):
        graph = office_graph(31)
        with patch.object(mod, "fetch", return_value=html(graph)):
            self.assertEqual(mod.validate("/", mod.PAGES["/"]), graph)

    def test_missing_graph_retry_recovers(self):
        graph = office_graph(31)
        missing = "<html><head></head><body></body></html>"
        with patch.object(mod, "fetch", side_effect=[missing, html(graph)]) as fetch:
            with patch.object(mod.time, "sleep") as sleep:
                self.assertEqual(mod.validate_live_with_retry("/"), graph)
                self.assertEqual(fetch.call_count, 2)
                sleep.assert_called_once_with(3)

    def test_persistent_missing_graph_fails_without_replacing_mirror(self):
        path = "/wikiai-hu/"
        original = office_graph(31)
        missing = "<html><head></head><body></body></html>"
        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / "wikiai-hu.jsonld"
            target.write_text(json.dumps(original), encoding="utf-8")
            with patch.object(mod, "PAGES", {path: 27}), patch.object(mod, "MIRRORS", {path: target}):
                with patch.object(mod, "fetch", return_value=missing) as fetch:
                    with patch.object(mod.time, "sleep"):
                        self.assertEqual(mod.main(["--sync"]), 1)
                    self.assertEqual(fetch.call_count, 3)
                self.assertEqual(json.loads(target.read_text(encoding="utf-8")), original)

    def test_invalid_identity_is_not_retried(self):
        graph = office_graph(31)
        graph["@graph"][0]["founder"] = {"@id": "https://example.org/wrong"}
        with patch.object(mod, "fetch", return_value=html(graph)) as fetch:
            with patch.object(mod.time, "sleep") as sleep:
                with self.assertRaisesRegex(ValueError, "founder mismatch"):
                    mod.validate_live_with_retry("/")
                fetch.assert_called_once()
                sleep.assert_not_called()

    def test_identity_mismatch_still_fails(self):
        graph = office_graph(31)
        graph["@graph"][0]["founder"] = {"@id": "https://example.org/wrong"}
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "founder mismatch"):
                mod.validate("/", mod.PAGES["/"])

    def test_duplicate_id_rejected(self):
        graph = office_graph(31)
        graph["@graph"].append(graph["@graph"][0])
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "Repeated"):
                mod.validate("/", mod.PAGES["/"])

    def test_person_profile_and_duns(self):
        graph = profile_graph()
        path = "/szakertok/varhelyi-csanad/"
        with patch.object(mod, "fetch", return_value=html(graph)):
            self.assertEqual(mod.validate_directory_or_profile(path), graph)
        graph["@graph"][2]["duns"] = "000000000"
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "D-U-N-S"):
                mod.validate_directory_or_profile(path)

    def test_roster_consistency_reports_missing_external_partner(self):
        root = mod.BASE + "/szakertok/"
        url = root + "dr-olajos-jozsef/"
        manifest = {"people": [{"name": "Dr. Olajos József", "canonical_url": url,
                                 "relationship_to_wikiai": "external_professional_partner"}]}
        internal = {"@type": "ItemList", "@id": root + "#internal-team-list",
                    "numberOfItems": 0, "itemListElement": []}
        external = {"@type": "ItemList", "@id": root + "#external-partner-list",
                    "numberOfItems": 0, "itemListElement": []}
        graph = {"@graph": [internal, external]}
        self.assertEqual(mod.roster_issues(graph, manifest),
                         ["Missing published expert in team HFCM graph: " + url])
        person = {"@type": "Person", "@id": url + "#person",
                  "name": "Dr. Olajos József", "url": url}
        graph["@graph"].append(person)
        external["itemListElement"] = [{"@type": "ListItem", "position": 1,
                                         "item": {"@id": person["@id"]}}]
        external["numberOfItems"] = 1
        self.assertEqual(mod.roster_issues(graph, manifest), [])
        external["numberOfItems"] = 2
        self.assertTrue(any("count differs" in issue
                            for issue in mod.roster_issues(graph, manifest)))

    def test_olajos_profile_identity_and_first_mirror(self):
        path = "/szakertok/dr-olajos-jozsef/"
        canonical = mod.BASE + path
        graph = {"@context": "https://schema.org", "@graph": [
            {"@type": "ProfilePage", "@id": canonical + "#webpage",
             "url": canonical, "publisher": {"@id": mod.ORG},
             "mainEntity": {"@type": "Person", "@id": canonical + "#person",
                            "name": "Dr. Olajos József", "url": canonical}},
            {"@type": "Organization", "@id": mod.ORG, "name": "WikiAI.hu"},
        ] + [{"@type": "Thing", "@id": canonical + "#fixture-" + str(i)}
             for i in range(10)]}
        self.assertEqual(mod.MIRRORS[path].as_posix(), "wikiai/people/dr-olajos-jozsef.jsonld")
        with patch.object(mod, "fetch", return_value=html(graph)):
            self.assertEqual(mod.validate_directory_or_profile(path), graph)
            with tempfile.TemporaryDirectory() as td:
                target = Path(td) / "dr-olajos-jozsef.jsonld"
                with patch.object(mod, "PAGES", {}), patch.object(mod, "MIRRORS", {path: target}):
                    self.assertEqual(mod.main([]), 1)
                    self.assertFalse(target.exists())
                    self.assertEqual(mod.main(["--sync"]), 0)
                    self.assertEqual(json.loads(target.read_text(encoding="utf-8")), graph)
                    self.assertEqual(mod.main([]), 0)
        graph["@graph"][0]["mainEntity"]["name"] = "Wrong identity"
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "identity mismatch"):
                mod.validate_directory_or_profile(path)

    def test_active_editor_entity_home_is_not_a_legacy_id(self):
        base = mod.BASE + "/szakertok/"
        profile = mod.EDITOR_PROFILE
        person = {"@type": "Person", "@id": mod.EDITOR_ENTITY_HOME,
                  "name": "Várhelyi Csanád", "url": "https://www.varhelyicsanad.hu/",
                  "mainEntityOfPage": {"@id": profile + "#webpage"}}
        graph = {"@graph": [
            {"@type": "ProfilePage", "@id": profile + "#webpage", "url": profile},
            {"@type": "ItemList", "@id": base + "#internal-team-list", "numberOfItems": 1,
             "itemListElement": [{"@type": "ListItem", "position": 1, "item": {"@id": person["@id"]}}]},
            {"@type": "ItemList", "@id": base + "#external-partner-list", "numberOfItems": 0,
             "itemListElement": []}, person]}
        manifest = {"people": [{"name": "Várhelyi Csanád", "canonical_url": profile,
                                "relationship_to_wikiai": "responsible_editor"}]}
        self.assertEqual(mod.roster_issues(graph, manifest), [])
        person["url"] = "https://www.example.org/"
        self.assertTrue(any("noncanonical" in x for x in mod.roster_issues(graph, manifest)))

    def test_retired_founder_is_rejected(self):
        graph = office_graph(31)
        graph["@graph"][0]["founder"] = {"@id": mod.LEGACY_FOUNDER}
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "retired founder"):
                mod.validate("/", mod.PAGES["/"])

    def test_founder_profile_identity_and_first_mirror(self):
        path = "/szakertok/varhelyi-viktoria/"
        canonical = mod.BASE + path
        person = {"@type": "Person", "@id": mod.FOUNDER, "url": canonical,
                  "name": "Várhelyi Viktória", "mainEntityOfPage": {"@id": canonical + "#webpage"}}
        graph = {"@context": "https://schema.org", "@graph": [
            {"@type": "ProfilePage", "@id": canonical + "#webpage", "url": canonical,
             "mainEntity": {"@id": mod.FOUNDER}, "publisher": {"@id": mod.ORG}}, person,
            {"@type": "Organization", "@id": mod.ORG, "name": "WikiAI.hu", "founder": {"@id": mod.FOUNDER}},
        ] + [{"@type": "Thing", "@id": canonical + "#fixture-" + str(i)} for i in range(12)]}
        self.assertEqual(mod.MIRRORS[path].as_posix(), "wikiai/people/varhelyi-viktoria.jsonld")
        with patch.object(mod, "fetch", return_value=html(graph)):
            self.assertEqual(mod.validate_directory_or_profile(path), graph)
        person["jobTitle"] = "Retired professional role"
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "Founder-only profile"):
                mod.validate_directory_or_profile(path)
        del person["jobTitle"]
        person["url"] = mod.LEGACY_FOUNDER.split("#")[0]
        with patch.object(mod, "fetch", return_value=html(graph)):
            with self.assertRaisesRegex(ValueError, "Unexpected founder profile URL"):
                mod.validate_directory_or_profile(path)

    def test_profile_enrollment_coverage(self):
        known = "/szakertok/simon-imre/"
        missing = "/szakertok/varhelyi-viktoria/"
        manifest = {"people": [{"canonical_url":mod.BASE + known},
                                {"canonical_url":mod.BASE + missing}]}
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / mod.MIRRORS[known]
            target.parent.mkdir(parents=True)
            target.write_text("{}")
            self.assertEqual(mod.missing_profile_mirrors(manifest, root),
                             ["Published profile has no managed JSON-LD mirror: " + mod.BASE + missing])
            (root / mod.MIRRORS[missing]).write_text("{}")
            self.assertEqual(mod.missing_profile_mirrors(manifest, root), [])


if __name__ == "__main__":
    unittest.main()
