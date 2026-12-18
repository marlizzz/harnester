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


def graph(definition):
    require(type(definition["version"]) is int and definition["version"] == 1, "Unsupported backlog version")
    identifier(definition["id"])
    for field in ("title", "strategy", "rationale"):
        require(words(definition[field]), f"Missing {field}")
    require(definition["granularity"] in ("Coarse", "Standard", "Fine"), "Invalid granularity")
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


def markdown(ticket, *, legacy_labels=False):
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
