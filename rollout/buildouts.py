"""Order feature intakes and print a starter plan or optional coverage sheet. No writes."""

import argparse
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import re
import sys

import yaml

from rollout.check_use_case import STATIONS, availability_errors
from rollout.plan_intake import ENTRY_TEAM, entries, review, text


CATALOG = Path(__file__).with_name("buildouts.yaml")


def ordered_features(rows):
    """Use explicit dependencies, not file order or the order of the 40 stations."""
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty list of buildouts")
    features = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("expected a buildout mapping")
        key = text(row.get("use_case"), "use_case")
        if key != row["use_case"] or not re.fullmatch(r"[a-z][a-z0-9-]*", key) or key in features:
            raise ValueError(f"{key}: invalid or duplicate feature ID")
        for field in ("source", "outcome", "question", "trial"):
            text(row.get(field), f"{key}.{field}")
        source = (CATALOG.parents[1] / row["source"]).resolve()
        if not source.is_relative_to(CATALOG.parents[1]) or not source.is_file():
            raise ValueError(f"{key}: missing source {row['source']}")
        for dependency in entries(row, "requires"):
            text(dependency, f"{key}.requires")
        if len(set(row["requires"])) != len(row["requires"]):
            raise ValueError(f"{key}: duplicate prerequisite")
        stations = entries(row, "stations")
        if not stations or any(not isinstance(s, str) or s not in STATIONS for s in stations):
            raise ValueError(f"{key}: invalid station list")
        if "manual" in row:
            text(row["manual"], f"{key}.manual")
            if any(field in row for field in ("via", *ENTRY_TEAM.values())):
                raise ValueError(f"{key}: manual discovery cannot submit team requests")
        else:
            via = text(row.get("via", "product"), f"{key}.via")
            if via not in ENTRY_TEAM or ENTRY_TEAM[via] not in row:
                raise ValueError(f"{key}: missing contribution for route {via}")
            for team in ENTRY_TEAM.values():
                if team in row:
                    text(row[team], f"{key}.{team}")
        features[key] = {**row, "revision": text(row.get("revision", "1"), f"{key}.revision")}
    for key, row in features.items():
        for dependency in row["requires"]:
            if dependency not in features:
                raise ValueError(f"{key}: unknown prerequisite {dependency}")
    graph = TopologicalSorter({key: row["requires"] for key, row in features.items()})
    try:
        return {key: features[key] for key in graph.static_order()}
    except CycleError as exc:
        raise ValueError(f"feature cycle: {' -> '.join(exc.args[1])}") from None


def for_target(features, target):
    """Keep only the target and its prerequisites in dependency order."""
    needed = {target}
    for key in reversed(features):
        if key in needed:
            needed.update(features[key]["requires"])
    return {key: features[key] for key in features if key in needed}


def requirements(feature, features):
    return {key: features[key]["revision"] for key in feature["requires"]}


def available_features(features, sheets, environment):
    """Only credit explicit local evidence, including the full prerequisite chain."""
    available = set()
    if not environment or environment == "FILL":
        return available
    for key, feature in features.items():
        sheet = sheets.get(key)
        if not sheet or availability_errors(sheet):
            continue
        if sheet.get("environment_id") != environment or sheet["use_case"] != key:
            continue
        if sheet["revision"] != feature["revision"] or sheet.get("requires") != requirements(feature, features):
            continue
        if not available.issuperset(feature["requires"]):
            continue
        if sheet["review"].get("available") is True:
            available.add(key)
    return available


def intake(feature, features, available, environment):
    key = feature["use_case"]
    required = requirements(feature, features)
    missing = [name for name in required if name not in available]
    work = []
    if key in available:
        next_action = "Review the existing evidence before reuse. Do not submit another request."
    elif "manual" in feature:
        next_action = text(feature["manual"], f"{key}.manual")
    else:
        task = {
            "id": key, "via": feature.get("via", "product"),
            "stations": feature["stations"], "expected": feature["trial"],
            "depends_on": [], "status": "planned",
        }
        for team in ("engineering", "administration"):
            if team in feature:
                task[team] = feature[team]
        if missing:
            task.update(status="held", reason="Unverified prerequisites: " + ", ".join(missing))
        work.append(task)
        next_action = "Review the proposed trial with the customer and responsible team before submission."
    if missing:
        next_action = "Hold delivery. Review prerequisites: " + ", ".join(missing) + ". Then: " + next_action
    return {
        "use_case": key,
        "revision": feature["revision"],
        "environment_id": environment or "FILL",
        "requires": required,
        "requester_view": "not stated",
        "routing_reason": feature.get("manual") or "Proposed contributions from " + feature["source"],
        "reported": [
            {"field": "outcome", "value": feature["outcome"],
             "source": f"rollout/buildouts.yaml: {key}, based on {feature['source']}"},
            {"field": "measure.target", "value": "Proposed trial: " + feature["trial"],
             "source": f"rollout/buildouts.yaml: {key}. Not an agreement."},
        ],
        "assumptions": [],
        "questions": [feature["question"]],
        "next_review": next_action,
        "work": work,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--case", help="Print this feature's intake plan instead of the inventory")
    selection.add_argument("--target", help="List only this feature and its prerequisites")
    parser.add_argument("--draft", action="store_true", help="With --case, print an optional coverage sheet")
    parser.add_argument("--environment", help="Target environment ID, not a deployment command")
    parser.add_argument("--records", type=Path, help="Directory of reviewed <use_case>.yaml sheets")
    args = parser.parse_args()
    if args.draft and not args.case:
        parser.error("--draft needs --case")
    if args.records and (not args.environment or not args.records.is_dir()):
        parser.error("--records needs an existing directory and --environment")
    try:
        features = ordered_features(yaml.safe_load(CATALOG.read_text()))
        target = args.case or args.target
        if target:
            if target not in features:
                parser.error(f"unknown case {target}")
            features = for_target(features, target)
        if args.environment is not None:
            args.environment = text(args.environment, "environment")
        sheets = {}
        if args.records:
            for key in features:
                path = args.records / f"{key}.yaml"
                if path.is_file():
                    sheets[key] = yaml.safe_load(path.read_text())
        available = available_features(features, sheets, args.environment)
        if args.case:
            if args.case in sheets:
                parser.error(f"{args.case}: resume the existing record; do not start a duplicate")
            plan = intake(features[args.case], features, available, args.environment)
            sheet, _ = review(plan)
            print(yaml.safe_dump(sheet if args.draft else plan, sort_keys=False, allow_unicode=True), end="")
        else:
            print(f"{len(available)}/{len(features)} available by recorded evidence. Planning only.")
            for key, feature in features.items():
                missing = [name for name in feature["requires"] if name not in available]
                if key in available:
                    status = "available"
                elif missing:
                    status = "needs " + ", ".join(missing)
                elif key in sheets:
                    status = "review existing record; availability unverified"
                else:
                    status = "manual intake" if "manual" in feature else "open for intake"
                print(f"{key}: {status}")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
