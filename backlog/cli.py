"""Run from the target project. Provider selection uses the skill's merged settings."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backlog import execution
from backlog.local import Local, directory, document
from backlog.model import digest, graph, markdown, require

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


def run(args, data):
    project = Path.cwd()
    require(args.adapter in PROVIDERS, f"Unknown ticket adapter: {args.adapter}")
    if args.command in ("validate", "publish"):
        dag = graph(data)
        fingerprint = digest(data)
        if args.command == "validate":
            return dict(digest=fingerprint, graph=dag, tickets_markdown="\n".join(markdown(t) for t in data["tickets"]))
        require(args.approved == fingerprint, "Approval digest differs from the submitted backlog")
        return PROVIDERS[args.adapter](project).publish(data)
    store = PROVIDERS[args.adapter](project)
    if args.command == "discover":
        matches = []
        for definition in store.discover():
            key = definition["id"]
            state = store.state(definition)
            if args.backlog is None or args.backlog == key:
                if args.backlog or any(r["status"] != "completed" for r in state["tickets"].values()):
                    matches.append(dict(backlog=key, title=definition["title"], ticket=None))
            if args.backlog in state["tickets"]:
                matches.append(dict(backlog=key, ticket=args.backlog))
        return matches
    require(args.backlog, "Supply a backlog ID")
    definition = store.definition(args.backlog)
    state = store.state(definition)
    if args.command == "show":
        return dict(definition=definition, graph=graph(definition), state=state,
                    progress=execution.progress(definition, state))
    require(args.ticket in state["tickets"], "Unknown ticket")
    if args.command == "ticket":
        return store.ticket(definition, args.ticket)

    def change(definition, state):
        record = state["tickets"][args.ticket]
        attempt = execution.transition(definition, state, args.ticket, args.event, data)
        checkpoint(project, args.adapter, args.backlog, args.ticket, record, args.event, data)
        return attempt

    return store.update(args.backlog, data["revision"], change)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter", required=True, help="effective tickets.adapter setting")
    parser.add_argument("command", choices=["validate", "publish", "discover", "show", "ticket", "update"])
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
