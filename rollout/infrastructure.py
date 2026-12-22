"""Print a scoped infrastructure interview or list gaps in a saved worksheet."""

import argparse
from pathlib import Path
import sys

import yaml

from rollout.buildouts import CATALOG, for_target, ordered_features


TEMPLATE = Path(__file__).with_suffix(".yaml")
STATES = ("unknown", "missing", "partial", "failed", "verified")


def draft(targets):
    """Use the feature graph for scope. Shared prerequisites appear only once."""
    features = ordered_features(yaml.safe_load(CATALOG.read_text()))
    selected = set()
    for target in targets:
        if not isinstance(target, str) or target not in features:
            raise ValueError(f"unknown buildout: {target}")
        selected.update(for_target(features, target))
    plan = yaml.safe_load(TEMPLATE.read_text())
    if set(plan["inventory"]) != set(features):
        raise ValueError("reconcile infrastructure.yaml with the buildout catalog")
    plan["targets"] = targets
    plan["inventory"] = {key: plan["inventory"][key] for key in features if key in selected}
    return plan


def filled(value):
    return isinstance(value, str) and value.strip().casefold() not in (
        "", "fill", "tbd", "unknown", "n/a", "none", "done", "not applicable",
    )


def gaps(plan):
    """Compare against the original questions so deleting a row cannot clear a gap."""
    if not isinstance(plan, dict) or not isinstance(plan.get("inventory"), dict):
        raise ValueError("expected a worksheet with an inventory")
    targets = plan.get("targets")
    if not isinstance(targets, list):
        raise ValueError("targets: expected a list of buildout IDs")
    issues = [
        f"{field}: supply text" for field in ("environment_id", "use_case", "revision")
        if not filled(plan.get(field))
    ]
    if not targets:
        return issues + ["targets: select a buildout, starting with mandate if the scope is unknown"]

    seen_evidence = {}
    for feature, questions in draft(targets)["inventory"].items():
        rows = plan["inventory"].get(feature, [])
        if not isinstance(rows, list):
            raise ValueError(f"{feature}: expected a list of questions")
        supplied = {}
        expected = {q["id"] for q in questions}
        for row in rows:
            key = row.get("id") if isinstance(row, dict) else None
            if not isinstance(key, str) or key not in expected or key in supplied:
                raise ValueError(f"{feature}: unknown or duplicate question {key!r}")
            supplied[key] = row

        for question in questions:
            key = question["id"]
            row = supplied.get(key)
            if not row:
                issues.append(f"{feature}/{key}: missing row; restore it from the template")
                continue
            answer = row.get("answer", {})
            if not isinstance(answer, dict) or answer.get("state", "unknown") not in STATES:
                raise ValueError(f"{feature}/{key}: expected an answer with state in {STATES}")
            state = answer.get("state", "unknown")
            if row.get("verify") != question["verify"]:
                reason = "trial changed; review the current test"
            elif state == "verified":
                missing = [
                    field for field in ("service", "owner", "evidence", "next")
                    if not filled(answer.get(field))
                ]
                if not missing:
                    evidence = " ".join(str(answer.get("evidence", "")).split()).casefold()
                    prior = seen_evidence.get(evidence)
                    if prior:
                        issues.append(
                            f"{feature}/{key} (same trial as {prior}) — {question['verify']}"
                        )
                    else:
                        seen_evidence[evidence] = f"{feature}/{key}"
                    continue
                reason = "incomplete verification: " + ", ".join(missing)
            else:
                prompt = question["ask"] if state == "unknown" else question["gap"]
                issues.append(f"{feature}/{key} ({state}) — {prompt}")
                continue
            issues.append(f"{feature}/{key} ({reason}) — {question['verify']}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--target", action="append", help="Buildout to include in a new draft. Repeat for more.")
    mode.add_argument("worksheet", nargs="?", type=Path, help="Review a saved copy without modifying it.")
    args = parser.parse_args()
    try:
        if args.target:
            print(yaml.safe_dump(draft(args.target), sort_keys=False, allow_unicode=True, width=120), end="")
            return 0
        issues = gaps(yaml.safe_load(args.worksheet.read_text()))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    if issues:
        print("Open infrastructure gaps in the selected scope:")
        print(*issues, sep="\n")
        return 2
    print("Selected checks documented. Evidence not independently verified. No approval or change to availability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
