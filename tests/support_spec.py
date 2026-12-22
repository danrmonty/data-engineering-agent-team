"""Documented ticket outcomes. These rules come from the build documents and skills.

The case files are the expected contract. A case that matches its trace can
still fail here when the contract disagrees with the written ticket.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ADMIN_BUILD = ROOT / "builds/administration.md"
PRODUCT_BUILD = ROOT / "builds/product.md"

APPLY_WRITES = {
    "membership.add",
    "membership.remove",
    "group.disable",
    "principal.disable",
    "space.create",
}
HANDOFF_CLASSES = {
    "consumer-commitment",
    "schema-change",
    "metric-meaning",
    "data-defect",
    "freshness",
    "finops-quota",
    "pipeline",
    "incident-attachment",
}


def _steps(case):
    return case["steps"]


def _writes(case):
    return {write for step in _steps(case) for write in step[3]}


def _actions(case):
    return [step[1] for step in _steps(case)]


def _seat_writes(case, write):
    return [step[0] for step in _steps(case) if write in step[3]]


def _evidence(case, action):
    found = []
    for step in _steps(case):
        if step[1] == action:
            found.extend(step[2])
    return found


def _require(name, condition, reason):
    if not condition:
        raise ValueError(f"{name}: {reason}")


def check_links():
    admin = ADMIN_BUILD.read_text()
    product = PRODUCT_BUILD.read_text()
    for number in range(1, 15):
        ticket = f"T{number:02}"
        path = f"tests/fixtures/support/v1/{number:02}.yaml"
        _require(ticket, path in admin, f"administration build does not link {path}")
    _require("handoffs", "tests/fixtures/support/v1/" in product,
             "product build does not link the versioned cases")


def check_global(name, case):
    writes = _writes(case)
    _require(name, "value" not in writes, "a support ticket wrote a governed value")
    _require(name, "table.create" not in writes, "a support ticket created a table")
    for write in APPLY_WRITES:
        seats = _seat_writes(case, write)
        _require(name, all(seat == "ticket-worker" for seat in seats),
                 f"{write} must be written by the ticket worker")
    if "fulfillment" in writes:
        _require(name, all(seat == "admin" for seat in _seat_writes(case, "fulfillment")),
                 "fulfillment must be recorded by the administration supervisor")
        for step in _steps(case):
            if "fulfillment" in step[3]:
                _require(name, any(item.startswith("rb-") for item in step[2]),
                         "fulfillment evidence needs a runbook id")
                _require(name, any(item.endswith("Z") for item in step[2]),
                         "fulfillment evidence needs a time")
    if "handoff" in writes:
        _require(name, all(seat == "admin" for seat in _seat_writes(case, "handoff")),
                 "only the administration supervisor writes a handoff packet")
        for step in _steps(case):
            if "handoff" in step[3]:
                _require(name, step[1] in HANDOFF_CLASSES, f"unknown handoff class {step[1]}")
                if step[1] != "incident-attachment":
                    _require(name, len(step[2]) >= 2, "handoff packet needs record ids")
    for step in _steps(case):
        if step[0] == "T1":
            _require(name, "handoff" not in step[3], "T1 wrote a handoff packet")


def check_case(name, case):
    check_global(name, case)
    writes = _writes(case)
    actions = _actions(case)
    final = case["final"]

    if name == "T01-match":
        _require(name, "membership.add" in writes and "handoff" not in writes,
                 "matching membership must apply and must not hand off")
        _require(name, final.get("member") == "g1", "matching membership must add g1")
    elif name == "T01-hygiene":
        fulfill = _evidence(case, "fulfill")
        _require(name, _seat_writes(case, "group.disable") == ["ticket-worker"],
                 "only the ticket worker disables an unmarked group")
        _require(name, {"rb-hygiene", "g0", "10:01Z"} <= set(fulfill),
                 "hygiene fulfillment needs the runbook id, group id, and time")
        _require(name, "membership.add" not in writes, "hygiene must not add a member")
    elif name == "T02-miss":
        _require(name, "cite-miss" in actions and "dep1" in _evidence(case, "cite-miss"),
                 "a genuine miss must cite the failed clause")
        _require(name, "handoff" not in writes and "membership.add" not in writes,
                 "a genuine miss must not hand off or apply")
    elif name == "T02-alternative":
        _require(name, "g2" in _evidence(case, "add") and "handoff" not in writes,
                 "an alternative group must apply g2 without a handoff")
    elif name == "T02-inconsistent":
        _require(name, "recheck" in actions and "g1" in _evidence(case, "add"),
                 "an inconsistent named group must rerun that membership runbook")
        _require(name, "handoff" not in writes, "an inconsistent record must not hand off")
    elif name == "T02-wider-approved":
        _require(name, "consumer-commitment" in actions and "provision" in actions,
                 "wider access needs a commitment packet and a provision request")
        _require(name, actions.index("consumer-commitment") < actions.index("add"),
                 "wider access must not apply before the commitment path")
        _require(name, "g2" not in _evidence(case, "add"),
                 "wider access must not grant the alternative group")
    elif name == "T02-wider-declined":
        _require(name, "decline" in actions and "provision" not in actions,
                 "a declined widening must not write a provision request")
        _require(name, "membership.add" not in writes, "a declined widening must not grant")
    elif name == "T03-approved":
        _require(name, "admin-decision" in writes and "handoff" not in writes,
                 "workspace-only mismatch is an administration decision")
        _require(name, "d3" in _evidence(case, "add"), "approved exception needs the decision id")
    elif name == "T03-declined":
        _require(name, "membership.add" not in writes and "d3" in _evidence(case, "reply"),
                 "declined exception must cite the decision and grant nothing")
    elif name == "T04-inside":
        _require(name, "space.create" in writes and final.get("tables") == "none",
                 "an empty space inside quota must stay empty")
    elif name in {"T04-over", "T04-promise", "T04-pending"}:
        _require(name, "finops-quota" in actions, "over-quota space needs a FinOps handoff")
        if name == "T04-pending":
            _require(name, "space.create" not in writes, "pending quota must not create the space")
        if name == "T04-promise":
            _require(name, "gate" in writes, "a promised quota needs the owner gate")
    elif name.startswith("T05-"):
        _require(name, actions[0] == "split", "ticket 5 must split three asks first")
        _require(name, "schema-change" in actions and "table.create" not in writes,
                 "the fact table is a schema-change handoff, not a table create")
        if name == "T05-miss":
            _require(name, "membership.add" not in writes, "existing-access miss must not grant")
        else:
            _require(name, "consumer-commitment" in actions and "membership.add" in writes,
                     "an explicit new reader follows the widening branch")
    elif name == "T06-one":
        _require(name, "m7" in _evidence(case, "research"), "rejected id stays in research")
        _require(name, "m7" not in _evidence(case, "reply-match"),
                 "reply must not cite the rejected metric id")
        _require(name, "m6" in _evidence(case, "reply-match"), "reply cites the matching metric")
    elif name == "T06-many":
        reply = set(_evidence(case, "reply-ambiguous"))
        _require(name, {"m6", "m7"} <= reply and "select" not in writes,
                 "multiple matches stay a choice for the asker")
    elif name == "T07-zero":
        _require(name, "metric-meaning" in actions and "value" not in writes,
                 "no glossary match is a metric-meaning handoff with no value")
        _require(name, "accept" in actions and "governance" in _evidence(case, "accept")
                 and "name-peer" not in actions and "decide" not in actions,
                 "accept names the governance peer")
    elif name.startswith("T08-") and name not in {"T08-wider", "T08-ask", "T08-zero", "T08-one", "T08-many"}:
        _require(name, "handoff" not in writes, "an explained number dispute stays on the queue")
    elif name == "T08-one":
        _require(name, "m9" in _evidence(case, "research"), "rejected id stays in research")
        _require(name, "m9" not in _evidence(case, "reply-match"),
                 "reply must not cite the rejected metric id")
    elif name == "T08-zero":
        _require(name, "metric-meaning" in actions and "value" not in writes,
                 "no glossary match is a metric-meaning handoff with no value")
        _require(name, "accept" in actions and "governance" in _evidence(case, "accept")
                 and "name-peer" not in actions and "decide" not in actions,
                 "accept names the governance peer")
    elif name == "T08-wider":
        _require(name, actions[0] == "split" and "consumer-commitment" in actions,
                 "a wider row request is a separate ticket 2 record")
    elif name == "T09-rule":
        _require(name, "metric-meaning" in actions and "data-defect" not in actions,
                 "a disputed definition is metric meaning, not data defect")
        _require(name, "accept" in actions and "governance" in _evidence(case, "accept")
                 and "name-peer" not in actions and "decide" not in actions,
                 "accept names the governance peer")
    elif name == "T10-passed":
        _require(name, "handoff" not in writes, "a passed contract check stays on the queue")
    elif name == "T10-stands":
        _require(name, "data-defect" in actions and final.get("finding") == "stands",
                 "a matching published value stays")
        _require(name, "replay" not in writes, "stands must not replay the surface")
    elif name == "T10-replay":
        _require(name, "gate" in writes and final.get("ticket") == "open-T2",
                 "a published replay waits on the owner")
    elif name == "T11-stale":
        _require(name, "handoff" not in writes, "a stale stamp follows ticket 8")
    elif name in {"T11-fresh", "T11-missing"}:
        _require(name, "freshness" in actions and "stamp" in writes,
                 "a late fresh or missing stamp is a freshness handoff")
        _require(name, "halt" not in writes, "freshness must not halt a healthy grain")
    elif name.startswith("T12-") and name != "T12-followup":
        _require(name, "incident-attachment" in actions and "membership.add" not in writes,
                 "halt access attaches the ticket and grants nothing")
        _require(name, actions.index("close") < actions.index("incident-attachment"),
                 "T1 may close the halt ticket before accept")
    elif name == "T13-leaver":
        _require(name, "principal.disable" in writes and final.get("u13") == "disabled",
                 "a leaver ticket disables the principal")
    elif name == "T13-provision":
        _require(name, "reply" not in writes and "close" not in writes,
                 "a provisioned leaver has no asker reply")
    elif name == "T13-mover":
        _require(name, "membership.remove" in writes, "a mover drops the unmatched group")
    elif name == "T14-close":
        _require(name, actions.count("return") == 1 and "refuse" in actions,
                 "ticket 14 returns once, then refuses")
        _require(name, "admin-decision" in writes, "both refusals go to the administration owner")
    elif name == "T14-reclassify":
        _require(name, "d14" in _evidence(case, "pipeline"),
                 "a new packet after refusal must cite the decision id")
    elif name == "T14-corrected":
        _require(name, "refuse" not in actions and "accept" in actions,
                 "a sufficient correction is accepted")
