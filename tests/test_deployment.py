"""Keep the deployment interview optional, resumable and free of invented readiness."""

from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import yaml

from rollout.buildouts import CATALOG, ordered_features
from rollout.deployment import TEMPLATE, guide, new_plan, scope, worksheet
from rollout.infrastructure import filled, gaps
from rollout.plan_intake import review


ROOT = TEMPLATE.parents[1]
EXAMPLE = TEMPLATE.with_name("deployment.example.yaml")
INTAKE = TEMPLATE.with_name("intake.example.yaml")
PACKAGE = TEMPLATE.with_name("agent-package.yaml")
BUILDS = (
    ROOT / "builds/intake.md",
    ROOT / "builds/product.md",
    ROOT / "builds/administration.md",
)


def cli(*args):
    return subprocess.run(
        [sys.executable, "-B", "-m", "rollout.deployment", *args],
        cwd=ROOT, capture_output=True, text=True,
    )


def filled_plan():
    plan = new_plan(["freshness-stamps"], ["engineering", "administration"])
    plan.update(
        use_case="finance-window-status", revision="1", environment_id="pilot-east",
        customer="Finance close team",
        outcome="Finance can tell whether yesterday's total is current before using it.",
        success="Finance names the cutoff and the allowed delay.",
        agent_scope="People keep the decisions. Agents rehearse serving and support.",
        next_review="Finance reviews the late-day walkthrough on Friday.",
    )
    for feature in plan["features"].values():
        feature.update(
            trigger="Finance opens the daily report.",
            on_failure="A missing stamp is never fresh.",
            lead="Metric Steward", operator="Named operator and backup",
            decision_owner="Data product owner",
        )
    for package in plan["agents"].values():
        package.update(builder="Named builder", roles="Selected roles only")
    plan["pilot"].update(
        audience_and_window="Finance close team for one week",
        stop_if="A late window appears fresh",
        fallback_and_owner="Operator restores the previous report",
    )
    return plan


class DeploymentTests(unittest.TestCase):
    def test_blank_start_asks_one_optional_question_and_writes_nothing(self):
        before = TEMPLATE.read_text()
        result = cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(TEMPLATE.read_text(), before)
        self.assertIn("Planning only. No services, permissions or approvals are assumed.", result.stdout)
        self.assertIn("Next question [outcome]", result.stdout)
        self.assertEqual(result.stdout.count("Next question"), 1)
        self.assertIn("skip this question", result.stdout)
        self.assertNotIn("ready to deploy", result.stdout.casefold())

    def test_skip_advances_without_counting_as_an_answer(self):
        plan = yaml.safe_load(TEMPLATE.read_text())
        plan["deferred"] = {"outcome": "Sponsor will name the first customer task on Monday."}
        text = guide(plan)
        self.assertIn("Next question [customer]", text)
        self.assertIn("Deferred [outcome]", text)
        self.assertNotIn("Goal:", text)
        plan["deferred"]["outcome"] = "FILL"
        with self.assertRaisesRegex(ValueError, "deferred.outcome"):
            guide(plan)

    def test_resume_keeps_open_work_and_refuses_draft_overwrite(self):
        before = EXAMPLE.read_text()
        result = cli(str(EXAMPLE))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(EXAMPLE.read_text(), before)
        self.assertIn("Goal: Finance can tell whether yesterday's total is current", result.stdout)
        self.assertIn("Next question [features.freshness-stamps.operator]", result.stdout)
        self.assertIn("Deferred [success]", result.stdout)
        self.assertIn("Deferred [environment_id]", result.stdout)
        self.assertIn("Resume: Walk through a late delivery with Finance", result.stdout)
        result = cli(str(EXAMPLE), "--draft")
        self.assertEqual(result.returncode, 2)
        self.assertIn("without draft options", result.stderr)

    def test_unknown_targets_stale_revisions_and_invalid_teams_are_errors(self):
        result = cli("--draft", "--target", "not-a-buildout")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown buildout", result.stderr)
        plan = new_plan(["freshness-stamps"])
        plan["features"]["freshness-stamps"]["revision"] = "0"
        with self.assertRaisesRegex(ValueError, "reconcile its revision"):
            scope(plan)
        plan = yaml.safe_load(EXAMPLE.read_text())
        plan["features"]["not-a-buildout"] = {"revision": "1"}
        with self.assertRaisesRegex(ValueError, "unknown or invalid feature"):
            scope(plan)
        plan = yaml.safe_load(EXAMPLE.read_text())
        plan["agents"]["platform"] = {"builder": "FILL", "roles": "FILL"}
        with self.assertRaisesRegex(ValueError, "unknown or invalid team"):
            scope(plan)

    def test_intake_seed_reuses_reported_goals_without_tickets_or_approvals(self):
        intake = yaml.safe_load(INTAKE.read_text())
        sheet, _ = review(intake)
        plan = new_plan(intake=intake)
        self.assertEqual(plan["use_case"], sheet["use_case"])
        self.assertEqual(plan["outcome"], sheet["outcome"])
        self.assertEqual(plan["success"], sheet["measure"]["target"])
        self.assertEqual(plan["environment_id"], "FILL")
        self.assertEqual(plan["features"], {})
        dumped = yaml.safe_dump(plan)
        self.assertNotIn("HELP-27", dumped)
        self.assertNotIn("approved", dumped.casefold())
        result = cli("--draft", "--intake", str(INTAKE), "--target", "freshness-stamps")
        self.assertEqual(result.returncode, 0, result.stderr)
        drafted = yaml.safe_load(result.stdout)
        self.assertEqual(drafted["use_case"], "finance-order-assistant")
        self.assertIn("freshness-stamps", drafted["features"])
        self.assertEqual(drafted["features"]["freshness-stamps"]["operator"], "FILL")

    def test_team_selection_scopes_infrastructure_without_clearing_gaps(self):
        cases = (
            (["freshness-stamps"], (), {"freshness-stamps"}, {"agent-evaluation", "environment-binding", "support-runbooks"}),
            # environment-binding requires support-runbooks, so engineering agents pull that chain too.
            (["freshness-stamps"], ("engineering",), {"environment-binding", "agent-evaluation", "support-runbooks"}, set()),
            (["freshness-stamps"], ("administration",), {"support-runbooks", "agent-evaluation"}, {"environment-binding"}),
            (["freshness-stamps"], ("engineering", "administration"), {"environment-binding", "support-runbooks", "agent-evaluation"}, set()),
            ((), ("intake",), {"agent-evaluation"}, {"environment-binding", "support-runbooks"}),
        )
        for targets, teams, present, absent in cases:
            with self.subTest(targets=targets, teams=teams):
                plan = new_plan(targets, teams)
                sheet = worksheet(plan)
                self.assertTrue(present <= set(sheet["inventory"]))
                self.assertFalse(absent & set(sheet["inventory"]))
                self.assertEqual(sheet["environment_id"], "FILL")
                issues = "\n".join(gaps(sheet))
                self.assertIn("(unknown)", issues)
                self.assertTrue(all(
                    row["answer"]["state"] == "unknown"
                    for group in sheet["inventory"].values()
                    for row in group
                ))
        empty = worksheet(new_plan())
        self.assertEqual(list(empty["inventory"]), ["mandate"])
        example = yaml.safe_load(EXAMPLE.read_text())
        sheet = worksheet(example)
        self.assertEqual(sheet["use_case"], "finance-window-status")
        self.assertEqual(sheet["revision"], "1")
        self.assertEqual(sheet["environment_id"], "FILL")
        self.assertIn("support-runbooks", sheet["inventory"])
        self.assertIn("environment-binding", sheet["inventory"])
        result = cli(str(EXAMPLE), "--infrastructure")
        self.assertEqual(result.returncode, 0, result.stderr)
        drafted = yaml.safe_load(result.stdout)
        self.assertEqual(drafted["targets"][0], "freshness-stamps")
        self.assertTrue(all(
            row["answer"]["state"] == "unknown"
            for group in drafted["inventory"].values()
            for row in group
        ))

    def test_a_complete_interview_still_claims_no_readiness(self):
        plan = filled_plan()
        text = guide(plan)
        self.assertIn("Planning only. No services, permissions or approvals are assumed.", text)
        self.assertIn("Review the handoff checklist", text)
        self.assertNotIn("Next question", text)
        for phrase in ("ready to deploy", "authorized to", "now available"):
            self.assertNotIn(phrase, text.casefold())
        sheet = worksheet(plan)
        self.assertEqual(sheet["environment_id"], "pilot-east")
        self.assertTrue(gaps(sheet))

    def test_templates_stay_blank_and_team_plans_cover_the_catalog(self):
        blank = yaml.safe_load(TEMPLATE.read_text())
        for field in ("use_case", "revision", "environment_id", "customer", "outcome", "success", "agent_scope", "next_review"):
            self.assertFalse(filled(blank[field]), field)
        self.assertEqual(blank["features"], {})
        self.assertEqual(blank["agents"], {})
        self.assertEqual(blank["deferred"], {})
        package = yaml.safe_load(PACKAGE.read_text())
        self.assertEqual(package["role_specs"][0]["tools"], [])
        self.assertEqual(package["builder"], "FILL")
        self.assertEqual(package["rehearsal_ref"], "FILL")
        catalog = ordered_features(yaml.safe_load(CATALOG.read_text()))
        coupled = "\n".join(
            path.read_text()
            for path in (ROOT / "docs/FIRST-PRINCIPLES.md", ROOT / "rollout/interview.md", CATALOG)
        )
        missing = [key for key in catalog if key not in coupled]
        self.assertEqual(missing, [])
        for path in (*BUILDS, ROOT / "README.md"):
            self.assertIn("planning interview", path.read_text().casefold())
        self.assertIn("interview.md", (ROOT / "skills/README.md").read_text())
        for path in BUILDS:
            self.assertIn("agent-package.yaml", path.read_text())

    def test_cli_draft_does_not_modify_working_copies(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "working.yaml"
            content = EXAMPLE.read_text()
            path.write_text(content)
            result = cli(str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(path.read_text(), content)
            result = cli("--draft", "--target", "freshness-stamps", "--team", "engineering")
            self.assertEqual(result.returncode, 0, result.stderr)
            drafted = yaml.safe_load(result.stdout)
            self.assertEqual(list(drafted["features"]), ["freshness-stamps"])
            self.assertEqual(list(drafted["agents"]), ["engineering"])
            self.assertEqual(drafted["features"]["freshness-stamps"]["revision"], "1")
            stale = deepcopy(drafted)
            stale["features"]["freshness-stamps"]["revision"] = "9"
            path.write_text(yaml.safe_dump(stale))
            result = cli(str(path), "--infrastructure")
            self.assertEqual(result.returncode, 1)
            self.assertIn("reconcile its revision", result.stderr)
            self.assertEqual(path.read_text(), yaml.safe_dump(stale))
