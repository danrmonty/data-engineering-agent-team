"""Suggest one next question, print a new deployment draft or scope its infrastructure interview."""

import argparse
from pathlib import Path
import sys

import yaml

from rollout import infrastructure
from rollout.buildouts import CATALOG, ordered_features
from rollout.infrastructure import filled
from rollout.plan_intake import review


TEMPLATE = Path(__file__).with_suffix(".yaml")
# These are planning dependencies for operating agents, not requirements for a conversation.
# agent-evaluation already depends on agent-runtime and the blackboard.
TEAM_TARGETS = {
    "intake": ("agent-evaluation",),
    "engineering": ("agent-evaluation", "environment-binding"),
    "administration": ("agent-evaluation", "support-runbooks"),
}


def new_plan(targets=(), teams=(), intake=None):
    plan = yaml.safe_load(TEMPLATE.read_text())
    if intake is not None:
        sheet, _ = review(intake)
        for field in ("use_case", "revision", "outcome"):
            plan[field] = sheet[field]
        plan["environment_id"] = intake.get("environment_id", "FILL")
        plan["success"] = sheet["measure"]["target"]
        plan["next_review"] = sheet["review"]["next_review"]

    catalog = ordered_features(yaml.safe_load(CATALOG.read_text()))
    for key in targets:
        if key not in catalog:
            raise ValueError(f"unknown buildout: {key}")
        feature = catalog[key]
        plan["features"][key] = {
            "revision": feature["revision"], "trigger": "FILL",
            "result": feature["outcome"], "on_failure": "FILL", "trial": feature["trial"],
            "lead": "FILL", "operator": "FILL", "decision_owner": "FILL",
        }
    for team in teams:
        plan["agents"][team] = {
            "builder": "FILL", "roles": "FILL", "package_ref": "FILL", "rehearsal_ref": "FILL",
        }
    return plan


def scope(plan):
    """Reconcile feature revisions before carrying the scope to a new worksheet."""
    if not isinstance(plan, dict):
        raise ValueError("expected a deployment plan")
    for group in ("features", "agents", "contacts", "records", "pilot", "deferred"):
        if not isinstance(plan.get(group, {}), dict):
            raise ValueError(f"{group}: expected a mapping")
    catalog = ordered_features(yaml.safe_load(CATALOG.read_text()))
    targets = []
    for key, feature in plan.get("features", {}).items():
        if key not in catalog or not isinstance(feature, dict):
            raise ValueError(f"unknown or invalid feature: {key}")
        if str(feature.get("revision")) != catalog[key]["revision"]:
            raise ValueError(f"{key}: reconcile its revision with the feature catalog before reuse")
        targets.append(key)
    for team, package in plan.get("agents", {}).items():
        if team not in TEAM_TARGETS or not isinstance(package, dict):
            raise ValueError(f"unknown or invalid team: {team}")
        targets.extend(TEAM_TARGETS[team])
    for key, follow_up in plan.get("deferred", {}).items():
        if not filled(follow_up):
            raise ValueError(f"deferred.{key}: name who can resolve it and when to revisit")
    return list(dict.fromkeys(targets))


def worksheet(plan):
    result = infrastructure.draft(scope(plan) or ["mandate"])
    for field in ("use_case", "revision", "environment_id"):
        if filled(plan.get(field)):
            result[field] = plan[field]
    return result


def questions(plan):
    """Only ask for planning decisions. Reviewers collect operational evidence separately."""
    for field, prompt in (
        ("outcome", "What do you want someone to be able to do?"),
        ("customer", "Who needs that result first?"),
        ("success", "What would count as a good result, and by when?"),
    ):
        if not filled(plan.get(field)):
            yield field, prompt
    if not plan.get("features"):
        yield "features", "Which task should we walk through first? The Coordinator can suggest a feature."
    for key, feature in plan.get("features", {}).items():
        for field, prompt in (
            ("trigger", "What starts this task?"),
            ("result", "What should the customer see?"),
            ("on_failure", "What should happen if the input is missing, late or wrong?"),
            ("trial", "What example will show that it works?"),
            ("lead", "Who will deliver this feature?"),
            ("operator", "Who will run it and respond to a failure?"),
            ("decision_owner", "Who can decide each change to this feature?"),
        ):
            if not filled(feature.get(field)):
                yield f"features.{key}.{field}", f"{key}: {prompt}"
    if not filled(plan.get("environment_id")):
        yield "environment_id", "Where will the first trial run? A proposed environment is enough for planning."
    if not filled(plan.get("agent_scope")):
        yield "agent_scope", "Which tasks need an agent, and which will people keep?"
    for team, package in plan.get("agents", {}).items():
        if not filled(package.get("roles")):
            yield f"agents.{team}.roles", f"Which {team} roles need to act in the first trial?"
        if not filled(package.get("builder")):
            yield f"agents.{team}.builder", f"Who will build and version the {team} agents?"
    for field, prompt in (
        ("audience_and_window", "Who can try this first, and for how long?"),
        ("stop_if", "What result would make you stop the trial?"),
        ("fallback_and_owner", "Who will stop it, and how can the customer continue safely?"),
    ):
        if not filled(plan.get("pilot", {}).get(field)):
            yield f"pilot.{field}", prompt
    if not filled(plan.get("next_review")):
        yield "next_review", "Who can resolve the next open decision, and when should we return to it?"


def guide(plan):
    targets = scope(plan)
    deferred = plan.get("deferred", {})
    lines = ["Planning only. No services, permissions or approvals are assumed."]
    if filled(plan.get("outcome")):
        lines.append("Goal: " + plan["outcome"])
    if targets:
        lines.append("Review these buildouts and their prerequisites: " + ", ".join(targets))
    for key, prompt in questions(plan):
        if key not in deferred:
            lines.append(f"Next question [{key}]: {prompt}")
            lines.append("You can skip this question, ask for a recommendation or pause here.")
            break
    else:
        lines.append("Review the handoff checklist in Plan 003 with the responsible people.")
    for key, follow_up in deferred.items():
        lines.append(f"Deferred [{key}]: {follow_up}")
    if filled(plan.get("next_review")):
        lines.append("Resume: " + plan["next_review"])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", type=Path, help="Resume a saved deployment plan")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--draft", action="store_true", help="Print a new optional checkpoint")
    mode.add_argument("--infrastructure", action="store_true", help="Print a new scoped infrastructure worksheet")
    parser.add_argument("--target", action="append", default=[], help="Requested feature ID. Repeat for more.")
    parser.add_argument("--team", action="append", choices=TEAM_TARGETS, default=[], help="Agent team to build")
    parser.add_argument("--intake", type=Path, help="Seed a draft from an existing intake plan")
    args = parser.parse_args()
    if args.plan and (args.draft or args.target or args.team or args.intake):
        parser.error("resume the current plan without draft options; merge changes into the working copy")
    try:
        if args.plan:
            plan = yaml.safe_load(args.plan.read_text())
        else:
            intake = yaml.safe_load(args.intake.read_text()) if args.intake else None
            plan = new_plan(args.target, args.team, intake)
        if args.infrastructure:
            plan = worksheet(plan)
        if args.draft or args.infrastructure:
            print(yaml.safe_dump(plan, sort_keys=False, allow_unicode=True, width=120), end="")
        else:
            print(guide(plan))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
