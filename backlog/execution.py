"""Ticket transitions and selection. Filesystem evidence is checked by the runner."""
from datetime import datetime, timezone
import re
from uuid import uuid4

from .model import digest, identifier, require, strings, words

STATUSES = ("pending", "in_progress", "awaiting_approval", "completed", "blocked", "failed", "cancelled")
ACTIVE = {"in_progress", "awaiting_approval"}
PHASES = ("claimed", "running", "verified", "released", "finished")


def initial(definition):
    return dict(version=1, backlog_id=definition["id"], definition_digest=digest(definition),
                revision=0, tickets={t["id"]: dict(status="pending", attempts=[]) for t in definition["tickets"]})


def timestamp(value):
    require(words(value) and datetime.fromisoformat(value).utcoffset() is not None, "Invalid timestamp")


def validate(definition, state):
    base = initial(definition)
    for field in ("version", "backlog_id", "definition_digest"):
        require(type(state[field]) is type(base[field]) and state[field] == base[field], f"Invalid {field}")
    require(type(state["revision"]) is int and state["revision"] >= 0, "Invalid revision")
    records = state["tickets"]
    require(records.keys() == base["tickets"].keys(), "Ticket set mismatch")
    executions = set()
    for key, record in records.items():
        attempts = record["attempts"]
        status = record["status"]
        require(status in STATUSES and isinstance(attempts, list), f"{key}: invalid record")
        require(bool(attempts) == (status != "pending"), f"{key}: inconsistent attempts")
        for i, a in enumerate(attempts):
            eid = identifier(a["execution_id"])
            require(eid not in executions, "Duplicate execution ID")
            executions.add(eid)
            timestamp(a["started_at"])
            if a["ended_at"] is not None:
                timestamp(a["ended_at"])
            require(a["phase"] in PHASES and words(a["owner"]), "Invalid checkpoint or owner")
            require(a["status"] in STATUSES[1:], "Invalid attempt status")
            if i + 1 == len(attempts):
                require(a["status"] == status, "Status mismatch")
            else:
                require(a["status"] in ("blocked", "failed", "cancelled"), "Invalid prior attempt")
            require((a["ended_at"] is None) == (a["status"] in ACTIVE), "Invalid end time")
            require(isinstance(a["reason"], str), "Invalid reason")
            if a["status"] in ("blocked", "failed", "cancelled"):
                require(words(a["reason"]), "Missing stop reason")
            require(isinstance(a["verification"], str) and bool(a["verification"].strip()) == (a["phase"] in PHASES[2:]),
                    "Invalid verification evidence")
            require(strings(a["commits"]) and all(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", c)
                                                  for c in a["commits"]), "Invalid commit evidence")
            require(bool(a["commits"]) == (a["phase"] in PHASES[2:]), "Missing or premature commit evidence")
            require((a["phase"] == "finished") == (a["status"] == "completed"), "Invalid final checkpoint")
        if status in ACTIVE or status == "completed":
            ticket = next(t for t in definition["tickets"] if t["id"] == key)
            require(all(records[p]["status"] == "completed" for p in ticket["dependencies"]), "Prerequisite incomplete")
    require(sum(r["status"] in ACTIVE for r in records.values()) <= 1, "Multiple active attempts")


def progress(definition, state):
    records = state["tickets"]
    done = {k for k, r in records.items() if r["status"] == "completed"}
    unmet = {t["id"]: [p for p in t["dependencies"] if p not in done] for t in definition["tickets"]}
    eligible = [k for k, parents in unmet.items() if not parents and records[k]["status"] == "pending"]
    def score(key):
        return sum(b == key and a not in done for a, b, _ in definition["recommended"])
    eligible.sort(key=score)  # Stable sort preserves approved index order.
    active = next((k for k, r in records.items() if r["status"] in ACTIVE), None)
    return dict(counts={s: sum(r["status"] == s for r in records.values()) for s in STATUSES},
                unmet=unmet, eligible=eligible, active=active, next=active or next(iter(eligible), None))


def transition(definition, state, key, event, data):
    record = state["tickets"][key]
    status = record["status"]
    now = datetime.now(timezone.utc).isoformat()
    info = progress(definition, state)
    if event in ("claim", "retry"):
        allowed = ("pending",) if event == "claim" else ("failed", "cancelled", "blocked")
        require(status in allowed and not info["active"] and not info["unmet"][key], "Ticket unavailable")
        attempt = dict(execution_id="run-" + uuid4().hex, owner=uuid4().hex, phase="claimed",
                       started_at=now, ended_at=None, commits=[], verification="", reason="", status="in_progress")
        record["attempts"].append(attempt)
        status = "in_progress"
    else:
        require(status in ACTIVE, "No active attempt")
        attempt = record["attempts"][-1]
        require(data.get("owner") == attempt["owner"], "Attempt owner changed")
        phase = attempt["phase"]
        if event == "takeover":
            attempt["owner"] = uuid4().hex
        elif event in ("blocked", "failed", "cancelled"):
            require(words(data.get("reason")), "Supply a stop reason")
            require(phase not in ("verified", "released"), "Reconcile completion checkpoint before closing attempt")
            attempt.update(reason=data["reason"], ended_at=now)
            status = event
        elif event == "await" and phase == "running" and status == "in_progress":
            status = "awaiting_approval"
        elif event == "approve" and status == "awaiting_approval":
            status = "in_progress"
        else:
            require(status == "in_progress", "Design approval required")
            steps = {"start": ("claimed", "running"), "verify": ("running", "verified"),
                     "receipt": ("verified", "released"), "complete": ("released", "finished")}
            require(event in steps and phase == steps[event][0], "Invalid checkpoint transition")
            attempt["phase"] = steps[event][1]
            if event == "verify":
                attempt["commits"] = data["commits"]
                attempt["verification"] = data["verification"]
            if event == "complete":
                attempt["ended_at"] = now
                status = "completed"
    record["status"] = attempt["status"] = status
    state["revision"] += 1
    validate(definition, state)
    return attempt


def revise(current, definition, state):
    require(not any(record["status"] in ACTIVE for record in state["tickets"].values()),
            "Finish or reconcile the active execution before revising this backlog")
    previous = {ticket["id"]: ticket for ticket in current["tickets"]}
    proposed = {ticket["id"]: ticket for ticket in definition["tickets"]}
    updated = initial(definition)
    updated["revision"] = state["revision"] + 1
    for key, record in state["tickets"].items():
        if record["attempts"]:
            require(proposed.get(key) == previous[key], f"{key}: retain the attempted ticket unchanged")
        if key in proposed:
            updated["tickets"][key] = record
    validate(definition, updated)
    return updated
