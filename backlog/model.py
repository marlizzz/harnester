"""Approved backlog format and deterministic graph analysis."""
import hashlib
import json
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identifier(value):
    require(isinstance(value, str) and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", value),
            f"Invalid ID: {value!r}")
    return value


def words(value):
    return isinstance(value, str) and bool(value.strip())


def strings(values):
    return isinstance(values, list) and all(words(value) for value in values)


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


SHARED_FIELDS = ("sources", "requirements", "constraints", "engineering_instructions",
                 "scope", "exclusions", "open_decisions")
LIST_MARKER = re.compile(r"(?:[-+*]|[0-9]{1,9}[.)])(?:[ \t]|$)")


def graph(definition):
    require(type(definition["version"]) is int and definition["version"] == 1, "Unsupported backlog version")
    identifier(definition["id"])
    for field in ("title", "strategy", "rationale"):
        require(words(definition[field]), f"Missing {field}")
    require(definition["granularity"] in ("Coarse", "Standard", "Fine"), "Invalid granularity")
    if "base_digest" in definition:
        base = definition["base_digest"]
        require(isinstance(base, str) and re.fullmatch(r"[a-f0-9]{64}", base), "Invalid base digest")
    shared = definition.get("shared", {})
    require(isinstance(shared, dict) and shared.keys() <= set(SHARED_FIELDS), "Invalid shared context")
    for field, values in shared.items():
        require(strings(values), f"Invalid shared {field}")
    tickets = definition["tickets"]
    require(isinstance(tickets, list) and tickets, "Expected tickets")
    deps = {}
    for ticket in tickets:
        key = identifier(ticket["id"])
        require(key not in deps, f"Duplicate ticket {key}")
        for field in ("title", "group", "objective", "context", "scope"):
            require(words(ticket[field]), f"{key}: missing {field}")
        for field in ("requirements", "acceptance", "sources", "constraints", "dependencies", "exclusions"):
            values = ticket[field]
            require(strings(values), f"{key}: invalid {field}")
            if field in ("requirements", "acceptance", "sources"):
                require(values, f"{key}: empty {field}")
        require(strings(ticket.get("relevant_files", [])), f"{key}: invalid relevant files")
        deps[key] = ticket["dependencies"]
        require(len(set(deps[key])) == len(deps[key]), f"{key}: duplicate dependency")
    for key, parents in deps.items():
        require(set(parents) <= deps.keys(), f"{key}: unknown prerequisite")

    relations = {}
    for kind in ("recommended", "conflicts"):
        edges = definition[kind]
        require(isinstance(edges, list), f"Invalid {kind}")
        seen = set()
        for a, b, reason in edges:
            require(a in deps and b in deps and a != b and words(reason), f"Invalid {kind} edge")
            pair = frozenset((a, b)) if kind == "conflicts" else (a, b)
            require(pair not in seen, f"Duplicate {kind} edge")
            seen.add(pair)
        relations[kind] = edges

    waves = []
    done = set()
    while len(done) < len(deps):
        wave = [key for key, parents in deps.items() if key not in done and set(parents) <= done]
        require(wave, "Cycle in hard dependencies")
        waves.append(wave)
        done.update(wave)
    return dict(nodes=list(deps), hard=[[p, k] for k, parents in deps.items() for p in parents],
                waves=waves, **relations)


def validate_ticket_format(definition):
    """Check inputs to the Markdown renderer after graph validation."""
    for ticket in definition["tickets"]:
        key = ticket["id"]
        require("\n" not in ticket["title"] and "\r" not in ticket["title"],
                f"{key}: title must fit on one line")
        for index, criterion in enumerate(ticket["acceptance"], start=1):
            require(not any(LIST_MARKER.match(line.lstrip()) for line in criterion.splitlines()),
                    f"{key}: acceptance entry {index} contains a Markdown list marker; "
                    "supply separate unbulleted criteria")


def legacy_markdown(ticket, *, legacy_labels=False):
    labels = {} if legacy_labels else {"acceptance": "Acceptance Criteria", "sources": "Source Anchors"}
    lines = [f"# {ticket['id']} — {ticket['title']}"]
    for field in ("group", "objective", "context", "scope", "requirements", "acceptance",
                  "constraints", "dependencies", "sources", "exclusions"):
        lines.extend(["", "## " + labels.get(field, field.capitalize()), ""])
        value = ticket[field]
        if isinstance(value, str):
            lines.append(value)
        else:
            lines.extend(["- " + item for item in value] or ["None"])
    return "\n".join(lines) + "\n"


def section(label, value):
    body = value if isinstance(value, str) else "\n".join("- " + item.replace("\n", "\n  ") for item in value)
    return ["", "## " + label, "", body or "None"]


def markdown(ticket):
    lines = [f"# [{ticket['id']}] {ticket['title']}"]
    description = ticket["objective"] + "\n\n" + ticket["context"]
    for label, value in (
        ("Description", description),
        ("Scope", ticket["scope"]),
        ("Out of Scope", ticket["exclusions"]),
        ("Requirements", ticket["requirements"]),
        ("Acceptance Criteria", ticket["acceptance"]),
        ("Constraints", ticket["constraints"]),
        ("Relevant Files", ticket.get("relevant_files", [])),
        ("Dependencies", ticket["dependencies"]),
        ("Source References", ticket["sources"]),
    ):
        lines.extend(section(label, value))
    return "\n".join(lines) + "\n"


def overview(definition, dag, progress=None):
    lines = [f"# [{definition['id']}] {definition['title']}", "",
             f"{definition['strategy']} · {definition['granularity']}", "", definition["rationale"]]
    for field in SHARED_FIELDS:
        lines.extend(section(field.replace("_", " ").title(), definition.get("shared", {}).get(field, [])))
    inventory = []
    for ticket in definition["tickets"]:
        entry = f"[{ticket['id']}] {ticket['title']} ({ticket['group']})"
        if progress is not None:
            entry += f" — {progress['statuses'][ticket['id']]}"
        inventory.append(entry)
    lines.extend(section("Ticket inventory", inventory))
    lines.extend(section("Hard prerequisites", [f"{a} → {b}" for a, b in dag["hard"]]))
    lines.extend(section("Advisory order", [f"{a} → {b} ({reason})" for a, b, reason in dag["recommended"]]))
    lines.extend(section("Conflicts", [f"{a} ↔ {b} ({reason})" for a, b, reason in dag["conflicts"]]))
    lines.extend(section("Readiness waves", [", ".join(wave) for wave in dag["waves"]]))
    if progress is None:
        lines.extend(section("Execution progress", "Use the adapter’s show command for current statuses and readiness."))
    else:
        lines.extend(section("Execution progress", [f"{status} — {n}" for status, n in progress["counts"].items()]))
        lines.extend(section("Eligible tickets", progress["eligible"]))
        lines.extend(section("Unmet prerequisites",
                             [f"{key} requires {', '.join(parents)}"
                              for key, parents in progress["unmet"].items() if parents]))
    return "\n".join(lines) + "\n"
