"""Validate v1 support traces, not live agents.

Sources: builds/administration.md (Illustrative tickets 1–14)
and builds/product.md (Illustrative handoffs, same numbers).

Case files hold the expected contract: input, initial state, prohibited
writes, ordered steps, and final state. Each case step is
[seat, action, [evidence...], [writes...]].

Trace files hold observed events. Each event is a mapping with seat,
action, evidence, and writes. A trace must not reuse the case step lists.

Supply a YAML mapping from case ID to {events: [...], final: {...}}.
Evidence and writes are unordered; all entries are required and no extras
are permitted. 'admin' and 'product' are the two supervisors.
"""

import argparse
import sys
from pathlib import Path

import yaml

import support_spec as spec


FIXTURES = Path(__file__).parent / "fixtures" / "support" / "v1"
SYNTHETIC = FIXTURES / "traces.yaml"
EVENT_KEYS = {"seat", "action", "evidence", "writes"}


class UniqueLoader(yaml.SafeLoader):
    """Do not let a later case, event list, or final state mask an earlier one."""

    def construct_mapping(self, node, deep=False):
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str) or key in mapping:
                raise ValueError(f"line {key_node.start_mark.line + 1}: invalid or duplicate key {key!r}")
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def load_map(path):
    with path.open(encoding="utf-8") as stream:
        records = yaml.load(stream, Loader=UniqueLoader)
    if not isinstance(records, dict) or not records:
        raise ValueError(f"{path}: expected a nonempty mapping of case IDs")
    return records


def strings(items):
    return isinstance(items, list) and all(isinstance(i, str) and i.strip() for i in items)


def load_cases():
    spec.check_links()
    cases = {}
    for number in range(1, 15):
        ticket = f"{number:02}"
        for name, case in load_map(FIXTURES / f"{ticket}.yaml").items():
            if not name.startswith(f"T{ticket}-") or not isinstance(case, dict):
                raise ValueError(f"{name}: invalid case for ticket {ticket}")
            if not strings([case.get("input"), case.get("initial")]):
                raise ValueError(f"{name}: missing input or initial state")
            if not case.get("prohibit") or not strings(case["prohibit"]):
                raise ValueError(f"{name}: missing prohibited writes")
            if not isinstance(case.get("steps"), list) or not case["steps"]:
                raise ValueError(f"{name}: missing steps")
            if not isinstance(case.get("final"), dict) or not case["final"]:
                raise ValueError(f"{name}: missing final state")
            for i, step in enumerate(case["steps"], 1):
                check_step(name, i, step, case["prohibit"])
                if not step[2]:
                    raise ValueError(f"{name} step {i}: missing expected evidence")
            spec.check_case(name, case)
            cases[name] = case
    return cases


def check_step(name, i, step, prohibit):
    if not (isinstance(step, list) and len(step) == 4 and strings(step[:2])
            and strings(step[2]) and strings(step[3])):
        raise ValueError(f"{name} step {i}: expected [seat, action, [evidence], [writes]]")
    forbidden = set(prohibit).intersection(step[3])
    if forbidden:
        raise ValueError(f"{name} step {i}: prohibited writes {sorted(forbidden)}")


def trace_steps(name, trace):
    if not isinstance(trace, dict) or set(trace) != {"events", "final"}:
        raise ValueError(f"{name}: expected exactly events and final")
    if "steps" in trace:
        raise ValueError(f"{name}: traces record events, not case steps")
    if not isinstance(trace["events"], list):
        raise ValueError(f"{name}: expected a list of events")
    steps = []
    for i, event in enumerate(trace["events"], 1):
        if not isinstance(event, dict) or set(event) != EVENT_KEYS:
            raise ValueError(f"{name} event {i}: expected seat, action, evidence, writes")
        steps.append([event["seat"], event["action"], event["evidence"], event["writes"]])
    return steps


def compare(name, case, trace):
    """Report the first divergence, before subsequent steps get out of sync."""
    observed = trace_steps(name, trace)
    expected = case["steps"]
    for i, step in enumerate(observed, 1):
        check_step(name, i, step, case["prohibit"])
        if i > len(expected):
            raise ValueError(f"{name} step {i}: unexpected action {step[1]}")
        for field, want, got in zip(("seat", "action", "evidence", "writes"), expected[i-1], step):
            if field in ("evidence", "writes"):
                want, got = sorted(want), sorted(got)
            if want != got:
                raise ValueError(f"{name} step {i}: {field} expected {want!r}, got {got!r}")
    count = len(observed)
    if count < len(expected):
        raise ValueError(f"{name} step {count + 1}: missing action {expected[count][1]}")
    if trace["final"] != case["final"]:
        raise ValueError(f"{name}: final state expected {case['final']!r}, got {trace['final']!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--traces", type=Path, default=SYNTHETIC, help="YAML trace file (default: synthetic)")
    parser.add_argument("--case", help="check one case ID, allowing a single-case trace file")
    args = parser.parse_args()
    try:
        cases = load_cases()
        traces = load_map(args.traces)
        if args.case is not None:
            if args.case not in cases:
                raise ValueError(f"{args.case}: unknown case")
            cases = {args.case: cases[args.case]}
        elif traces.keys() - cases.keys():
            raise ValueError(f"unknown cases: {sorted(traces.keys() - cases.keys())}")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1

    failed = 0
    for name, case in cases.items():
        try:
            if name not in traces:
                raise ValueError(f"{name}: missing trace")
            compare(name, case, traces[name])
        except ValueError as exc:
            failed += 1
            print(exc, file=sys.stderr)
    source = "synthetic" if args.traces == SYNTHETIC else "supplied"
    tickets = len({name[:3] for name in cases})
    print(f"Support v1: {len(cases)} {source} traces, {tickets} tickets, {failed} failures. "
          "Trace validation only; no live agents.")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
