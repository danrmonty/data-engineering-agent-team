"""Exercise the blank baseline, the standard intake path and scoped reuse."""

from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import yaml

from rollout.buildouts import (
    CATALOG, available_features, for_target, intake, ordered_features, requirements,
)
from rollout.check_use_case import STATIONS, availability_errors, validate
from rollout.plan_intake import TEMPLATE, review


def cli(*args, check=True):
    return subprocess.run(
        [sys.executable, "-B", "-m", "rollout.buildouts", *args],
        cwd=CATALOG.parents[1], text=True, capture_output=True, check=check,
    )


class BuildoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.features = ordered_features(yaml.safe_load(CATALOG.read_text()))
        cls.synthetic = yaml.safe_load(TEMPLATE.read_text().replace("FILL", "synthetic"))

    def evidence(self, key):
        feature = self.features[key]
        sheet = deepcopy(self.synthetic)
        sheet.update(
            use_case=key, revision=feature["revision"], environment_id="test",
            requires=requirements(feature, self.features),
        )
        sheet["review"].update(
            available=True, recommendation="Maintain: simulated trial met its target",
            verification_ref="test-run", decision_ref="test-decision",
        )
        return sheet

    def test_empty_environment_starts_with_a_conversation(self):
        result = cli().stdout
        self.assertIn(f"0/{len(self.features)} available", result)
        self.assertEqual(result.count(": needs "), len(self.features) - 1)
        self.assertIn("mandate: manual intake", result)
        plan = yaml.safe_load(cli("--case", "mandate").stdout)
        self.assertEqual(plan["requires"], {})
        self.assertEqual(plan["work"], [])
        self.assertIn("sponsor", plan["next_review"])
        self.assertIn("customer", plan["next_review"])

    def test_all_proposals_use_the_same_intake_and_optional_coverage_sheet(self):
        earlier = set()
        for key, feature in self.features.items():
            with self.subTest(key=key):
                self.assertTrue(earlier.issuperset(feature["requires"]))
                earlier.add(key)
                plan = intake(feature, self.features, set(), "test")
                sheet, lines = review(plan)
                self.assertEqual(sheet["environment_id"], "test")
                self.assertEqual(sheet["requires"], requirements(feature, self.features))
                self.assertEqual(sheet["outcome"], feature["outcome"])
                self.assertEqual(sheet["measure"]["target"], "Proposed trial: " + feature["trial"])
                self.assertEqual(sheet["measure"]["observed"], "FILL")
                self.assertEqual(sheet["applies_to"], [{"id": "FILL", "version": "FILL"}])
                self.assertIsNone(sheet["review"]["available"])
                self.assertEqual(sheet["review"]["decision_ref"], "FILL")
                for group in sheet["alignment"].values():
                    self.assertEqual(group[0]["agreement"], "FILL")
                self.assertCountEqual([row["id"] for row in sheet["stations"]], STATIONS)
                self.assertTrue(all(row["evidence"] == "FILL" for row in sheet["stations"]))
                self.assertTrue(validate(sheet))
                if "manual" in feature:
                    self.assertEqual(lines, [])
                else:
                    self.assertEqual(len(lines), 1)
                    self.assertIn("held:", lines[0])
                    self.assertNotIn("reference", plan["work"][0])

    def test_freshness_scope_and_delivery_routes(self):
        result = cli("--target", "freshness-stamps").stdout
        self.assertIn("mandate: manual intake", result)
        self.assertIn("freshness-stamps: needs snapshots, service-objectives, quarantine", result)
        for unrelated in ("streaming", "governed-answers", "agent-runtime"):
            self.assertNotIn(unrelated, result)
        plan = yaml.safe_load(cli("--case", "freshness-stamps", "--environment", "test").stdout)
        task, = plan["work"]
        self.assertEqual(task["via"], "product")
        self.assertIn("serving worker", task["engineering"])
        self.assertIn("Do not write", task["administration"])
        self.assertEqual(task["depends_on"], [])
        self.assertEqual(task["status"], "held")
        sheet = yaml.safe_load(cli("--case", "freshness-stamps", "--environment", "test", "--draft").stdout)
        self.assertEqual(sheet, review(plan)[0])
        support = intake(self.features["support-runbooks"], self.features, set(), "test")
        self.assertEqual(support["work"][0]["via"], "support")

    def test_ordinary_intake_cannot_turn_case_links_into_evidence(self):
        template = self.features["ingestion"]
        plan = intake(template, self.features, set(), "test")
        plan["work"][0]["status"] = "planned"
        plan["review"] = {"available": True, "decision_ref": "not-a-decision"}
        sheet, lines = review(plan)
        self.assertIsNone(sheet["review"]["available"])
        self.assertIn("verify prerequisites before briefing", lines[0])
        for invalid in (["catalog"], {"catalog": 1}, {"ingestion": "1"}):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "requires"):
                review({**plan, "requires": invalid})

    def test_invalid_buildouts(self):
        root = self.features["mandate"]
        for change, message in (
            ({"requires": ["unknown"]}, "unknown prerequisite"),
            ({"requires": ["mandate"]}, "cycle"),
            ({"manual": ""}, "manual"),
            ({"administration": "Create the first queue"}, "manual discovery"),
            ({"stations": ["D99"]}, "invalid station"),
            ({"revision": 2}, "revision"),
            ({"source": "missing-file.md"}, "missing source"),
            ({"use_case": "../mandate"}, "invalid or duplicate"),
        ):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, message):
                ordered_features([{**root, **change}])
        with self.assertRaisesRegex(ValueError, "duplicate feature"):
            ordered_features([root, root])
        with self.assertRaisesRegex(ValueError, "missing contribution"):
            ordered_features([{**self.features["ingestion"], "via": "support"}])

    def test_coverage_is_not_availability(self):
        for change in (
            {"available": None}, {"available": False}, {"available": "true"},
            {"decision_ref": "FILL"}, {"verification_ref": " "},
            {"recommendation": "Revise: missed the cutoff"}, {"recommendation": "Stop: trial failed"},
        ):
            with self.subTest(change=change):
                sheet = self.evidence("mandate")
                sheet["review"].update(change)
                sheet["released"] = True
                self.assertFalse(available_features(self.features, {"mandate": sheet}, "test"))
        sheet = self.evidence("mandate")
        sheet["measure"]["target"] = "Proposed trial: not agreed"
        self.assertFalse(available_features(self.features, {"mandate": sheet}, "test"))

    def test_prerequisites_must_match_scope_and_revision(self):
        for change in (
            {"environment_id": "different"}, {"use_case": "different"}, {"revision": "2"},
            {"requires": {"unknown": "1"}},
        ):
            with self.subTest(change=change):
                sheet = {**self.evidence("mandate"), **change}
                self.assertFalse(available_features(self.features, {"mandate": sheet}, "test"))
        sheets = {key: self.evidence(key) for key in ("mandate", "project-records")}
        sheets["project-records"]["requires"]["mandate"] = "0"
        self.assertEqual(available_features(self.features, sheets, "test"), {"mandate"})

    def test_reuse_does_not_require_forty_stations(self):
        sheet = self.evidence("mandate")
        sheet["stations"] = []
        del sheet["alignment"]
        del sheet["impact"]
        self.assertTrue(validate(sheet))
        self.assertEqual(availability_errors(sheet), [])
        self.assertEqual(available_features(self.features, {"mandate": sheet}, "test"), {"mandate"})
        sheet["measure"]["observed"] = "FILL"
        self.assertTrue(availability_errors(sheet))
        self.assertFalse(available_features(self.features, {"mandate": sheet}, "test"))

    def test_withdrawal_blocks_dependents_but_not_independent_work(self):
        features = for_target(self.features, "freshness-stamps")
        sheets = {key: self.evidence(key) for key in features}
        self.assertEqual(available_features(features, sheets, "test"), set(features))
        del sheets["freshness-stamps"]
        available = available_features(features, sheets, "test")
        plan = intake(features["freshness-stamps"], features, available, "test")
        self.assertEqual(plan["work"][0]["status"], "planned")
        sheets["catalog"]["review"]["available"] = False
        available = available_features(features, sheets, "test")
        self.assertIn("quarantine", available)
        self.assertIn("service-objectives", available)
        self.assertNotIn("snapshots", available)
        plan = intake(features["freshness-stamps"], features, available, "test")
        self.assertEqual(plan["work"][0]["reason"], "Unverified prerequisites: snapshots")

    def test_existing_sheet_opens_next_review_without_duplicate_submission(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "mandate.yaml"
            path.write_text(yaml.safe_dump(self.evidence("mandate")))
            args = ("--records", directory, "--environment", "test")
            status = cli("--target", "project-records", *args).stdout
            self.assertIn("1/2 available", status)
            self.assertIn("project-records: manual intake", status)
            self.assertIn("resume", cli("--case", "mandate", *args, check=False).stderr)
            self.assertNotEqual(cli("--records", directory, check=False).returncode, 0)
            self.assertEqual(list(path.parent.iterdir()), [path])
