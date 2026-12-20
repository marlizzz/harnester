"""Run from the target project with effective Harnester settings."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backlog import execution
from backlog.local import Local, directory, document
from backlog.model import digest, graph, markdown, overview, require, validate_ticket_format, words

PROVIDERS = {"local": Local}


def checkpoint(project, provider, key, ticket, record, event, data):
    if event not in ("start", "await", "approve", "verify", "receipt", "complete"):
        return
    attempt = record["attempts"][-1]
    eid = attempt["execution_id"]
    home = directory(project / ".harnester")
    folder = directory(directory(home / "tasks") / eid)
    if event == "complete":
        require(not folder.exists(), f"Workflow directory still present: {folder}")
        return
    state = document(folder / "task-state.json")
    require(state["task_id"] == eid and state["backlog"] == dict(provider=provider, backlog_id=key, ticket_id=ticket),
            f"{folder}: workflow binding mismatch")
    if event in ("await", "approve"):
        required = "awaiting_approval" if event == "await" else "in_progress"
        require(state["status"] == required, f"{folder}: expected {required}")
    if event == "verify":
        require(state["status"] == "in_progress" and state["workflow"]["blockers"] == [],
                "Unresolved workflow status or blockers")
        require({"dev", "review", "resolve"} <= set(state["workflow"]["completed_steps"]),
                "Implementation or review steps incomplete")
        commits = data["commits"]
        require(isinstance(commits, list) and commits, "Missing commit evidence")
        for commit in commits:
            require(isinstance(commit, str) and re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", commit),
                    "Expected full commit hash")
            subprocess.run(["git", "merge-base", "--is-ancestor", commit, "HEAD"], cwd=project, check=True)
    if event == "receipt":
        require(isinstance(state["resources"], list) and state["cleanup"] == {"status": "completed", "errors": []}
                and all(r["status"] == "released" for r in state["resources"]), "Resource cleanup incomplete")


def provider_name(override, settings):
    if override is not None:
        name = override
    else:
        require(isinstance(settings, dict), "Expected merged Harnester settings as a JSON object")
        tickets = settings.get("tickets", {})
        require(isinstance(tickets, dict), "Expected a mapping for tickets in Harnester settings")
        name = tickets.get("adapter", "local")
    require(words(name), "Set tickets.adapter to a nonempty adapter name in Harnester settings")
    require(name in PROVIDERS, f"Unknown ticket adapter {name!r}. Configure tickets.adapter with an installed "
                               f"adapter ({', '.join(sorted(PROVIDERS))}).")
    return name


def run(args, data):
    project = Path.cwd()
    provider = provider_name(args.adapter, args.settings)
    if args.command in ("validate", "publish"):
        dag = graph(data)
        fingerprint = digest(data)
        if args.command == "validate":
            validate_ticket_format(data)
            return dict(digest=fingerprint, graph=dag, backlog_markdown=overview(data, dag),
                        tickets_markdown="\n".join(markdown(t) for t in data["tickets"]))
        require(args.approved == fingerprint, "Approval digest differs from the submitted backlog")
        return PROVIDERS[provider](project).publish(data)
    store = PROVIDERS[provider](project)
    if args.command == "discover":
        matches = []
        for definition, _, state in store.discover():
            key = definition["id"]
            if args.backlog is None or args.backlog == key:
                if args.backlog or any(r["status"] != "completed" for r in state["tickets"].values()):
                    matches.append(dict(backlog=key, title=definition["title"], ticket=None))
            if args.backlog in state["tickets"]:
                matches.append(dict(backlog=key, ticket=args.backlog))
        return matches
    require(args.backlog, "Supply a backlog ID")
    definition, dag, state = store.snapshot(args.backlog)
    if args.command == "show":
        progress = execution.progress(definition, state)
        statuses = {key: record["status"] for key, record in state["tickets"].items()}
        return dict(definition=definition, graph=dag, state=state, progress=progress,
                    backlog_markdown=overview(definition, dag, dict(progress, statuses=statuses)))
    require(args.ticket in state["tickets"], "Unknown ticket")
    if args.command == "ticket":
        return store.ticket(definition, args.ticket)
    if args.command == "context":
        key = args.ticket
        info = execution.progress(definition, state)
        return dict(provider=provider, backlog=args.backlog, ticket=key, revision=state["revision"],
                    definition_digest=state["definition_digest"], ticket_markdown=store.ticket(definition, key),
                    shared=definition.get("shared", {}), graph=dag,
                    unmet=info["unmet"][key], eligible=key in info["eligible"],
                    state=state["tickets"][key])

    def change(definition, state):
        record = state["tickets"][args.ticket]
        attempt = execution.transition(definition, state, args.ticket, args.event, data)
        checkpoint(project, provider, args.backlog, args.ticket, record, args.event, data)
        return attempt

    return store.update(args.backlog, data["revision"], change)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--settings", type=json.loads, default={}, help="merged settings as JSON")
    selection.add_argument("--adapter", help="explicit provider, for example an existing execution binding")
    parser.add_argument("command", choices=["validate", "publish", "discover", "show", "ticket", "context", "update"])
    parser.add_argument("backlog", nargs="?")
    parser.add_argument("ticket", nargs="?")
    parser.add_argument("event", nargs="?")
    parser.add_argument("--approved", help="digest of explicitly approved definition")
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin) if args.command in ("validate", "publish", "update") else {}
        result = run(args, data)
        print(result if isinstance(result, str) else json.dumps(result, indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Backlog operation failed: {error}\n")


if __name__ == "__main__":
    main()
