"""Keep the infrastructure interview tied to the builds, not to a sample installation."""

from copy import deepcopy
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import yaml

from rollout.buildouts import CATALOG, ordered_features
from rollout.infrastructure import TEMPLATE, draft, gaps


ROOT = TEMPLATE.parents[1]


def cli(*args):
    return subprocess.run(
        [sys.executable, "-B", "-m", "rollout.infrastructure", *args],
        cwd=ROOT, capture_output=True, text=True,
    )


def documented_support():
    plan = draft(["support-entry"])
    plan.update(environment_id="test", use_case="pilot", revision="1")
    for group in plan["inventory"].values():
        for row in group:
            row["answer"].update(
                state="verified", service="Synthetic service v1", owner="Test operator",
                evidence=f"Drill {row['id']}: expected outcome observed",
                next="Repeat after a change",
            )
    return plan


class InfrastructureTests(unittest.TestCase):
    def test_questions_cover_buildouts_and_point_to_real_sources(self):
        inventory = yaml.safe_load(TEMPLATE.read_text())["inventory"]
        self.assertEqual(set(inventory), set(ordered_features(yaml.safe_load(CATALOG.read_text()))))
        seen = set()
        records = set()
        for feature, rows in inventory.items():
            self.assertTrue(rows, feature)
            for row in rows:
                with self.subTest(feature=feature, row=row["id"]):
                    self.assertNotIn(row["id"], seen)
                    seen.add(row["id"])
                    for field in ("ask", "verify", "gap"):
                        self.assertTrue(row[field].strip())
                    self.assertEqual(row["answer"]["state"], "unknown")
                    for field in ("service", "owner", "evidence", "next"):
                        self.assertEqual(row["answer"][field], "FILL")
                    file, anchor = row["source"].split("#")
                    headings = re.findall(r"^#+ (.+)$", (ROOT / file).read_text(), re.MULTILINE)
                    self.assertIn(anchor, {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings})
                    records.update(row.get("records", []))
        self.assertEqual(records, {p.stem for p in (ROOT / "environments/templates").glob("*.yaml")})

    def test_no_scope_is_not_a_pass_and_unknown_targets_are_errors(self):
        result = cli(TEMPLATE)
        self.assertEqual(result.returncode, 2)
        self.assertIn("targets: select", result.stdout)
        result = cli("--target", "not-a-buildout")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown buildout", result.stderr)

    def test_support_starts_without_a_queue_and_combined_scopes_share_prerequisites(self):
        result = cli("--target", "support-entry")
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = yaml.safe_load(result.stdout)
        self.assertEqual(list(plan["inventory"]), ["mandate", "project-records", "support-entry"])
        self.assertIn("support-entry/ticket-queue (unknown)", "\n".join(gaps(plan)))
        result = cli("--target", "freshness-stamps", "--target", "support-runbooks")
        self.assertEqual(result.returncode, 0, result.stderr)
        groups = yaml.safe_load(result.stdout)["inventory"]
        self.assertEqual([row["id"] for row in groups["blackboard"]].count("shared-memory"), 1)
        self.assertIn("service-objectives", groups)
        self.assertIn("support-runbooks", groups)
        self.assertNotIn("streaming", groups)

    def test_gap_guidance_and_retest_do_not_change_the_working_copy(self):
        plan = documented_support()
        duty = plan["inventory"]["support-entry"][1]
        with TemporaryDirectory() as directory:
            path = Path(directory) / "working.yaml"
            for state in ("partial", "missing", "failed", "verified"):
                with self.subTest(state=state):
                    duty["answer"]["state"] = state
                    content = yaml.safe_dump(plan)
                    path.write_text(content)
                    result = cli(path)
                    self.assertEqual(path.read_text(), content)
                    if state == "verified":
                        self.assertEqual(result.returncode, 0)
                        self.assertIn("No approval", result.stdout)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertIn(duty["gap"], result.stdout)
                        self.assertNotIn("ticket-queue", result.stdout)

    def test_omissions_and_a_changed_trial_cannot_clear_gaps(self):
        base = documented_support()
        for field in ("service", "owner", "evidence", "next"):
            plan = deepcopy(base)
            plan["inventory"]["mandate"][0]["answer"][field] = "FILL"
            self.assertIn(f"incomplete verification: {field}", gaps(plan)[0])
        del base["inventory"]["project-records"]
        base["inventory"]["mandate"][0]["verify"] = "Assume success."
        base["inventory"]["support-entry"].pop()
        issues = "\n".join(gaps(base))
        self.assertIn("case-archive: missing row", issues)
        self.assertIn("duty-roster: missing row", issues)
        self.assertIn("trial changed", issues)

    def test_one_trial_cannot_verify_two_rows(self):
        plan = documented_support()
        rows = [row for group in plan["inventory"].values() for row in group]
        rows[1]["answer"]["evidence"] = rows[0]["answer"]["evidence"]
        rows[1]["answer"]["service"] = rows[0]["answer"]["service"]
        issues = "\n".join(gaps(plan))
        self.assertIn(f"same trial as mandate/{rows[0]['id']}", issues)
        self.assertIn(rows[1]["id"], issues)
        self.assertNotIn(rows[2]["id"], issues)

    def test_bind_service_ports_are_worksheet_rows(self):
        inventory = yaml.safe_load(TEMPLATE.read_text())["inventory"]
        known = {row["id"] for rows in inventory.values() for row in rows}
        text = (ROOT / "rollout" / "bind-service.md").read_text()
        cited = set()
        for line in text.splitlines():
            if line.startswith(("Port:", "Untouched:")):
                cited.update(re.findall(r"`([a-z0-9-]+)`", line))
        required = {
            "environment-boundary", "compute-pools", "storage-retention",
            "feed-landing", "transformation-workspace", "report-distribution",
            "read-only-query", "promotion-and-halt", "metric-service",
        }
        self.assertLessEqual(required, cited)
        self.assertLessEqual(cited, known)

    def test_duplicate_question_or_invalid_state_is_an_error(self):
        plan = documented_support()
        rows = plan["inventory"]["support-entry"]
        rows[0]["answer"]["state"] = "approved"
        with self.assertRaisesRegex(ValueError, "state"):
            gaps(plan)
        rows.append(rows[0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            gaps(plan)
