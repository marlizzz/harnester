"""Filesystem ticket adapter. All writers serialize publication and revision checks."""
from contextlib import contextmanager
import fcntl
import json
import os
import re
from pathlib import Path
import tempfile

from . import execution
from .model import digest, encoded, graph, identifier, legacy_markdown, markdown, overview, require
from .model import validate_ticket_format


def directory(path, create=False):
    require(not path.is_symlink(), f"Symlink directory: {path}")
    if create:
        path.mkdir(exist_ok=True)
    require(not path.exists() or path.is_dir(), f"Expected directory: {path}")
    return path


def read(path):
    require(not path.is_symlink() and path.is_file(), f"Expected regular file: {path}")
    try:
        return path.read_bytes()
    except OSError as error:
        raise ValueError(f"{path}: {error}") from error


def document(path):
    try:
        return json.loads(read(path))
    except (UnicodeError, ValueError) as error:
        raise ValueError(f"{path}: {error}") from error


def sync_dir(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic(path, content, staging=None):
    with tempfile.NamedTemporaryFile(dir=staging or path.parent, prefix=".write-", delete=False) as stream:
        tmp = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(tmp, path)
            sync_dir(path.parent)
        finally:
            tmp.unlink(missing_ok=True)


class Local:
    def __init__(self, project):
        self.home = directory(Path(project).resolve() / ".harnester")
        self.base = directory(self.home / "backlogs")

    @contextmanager
    def writer(self):
        directory(self.home, True)
        directory(self.base, True)
        fd = os.open(self.base, os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            os.close(fd)

    def bundle(self, folder, key, fingerprint, *, original=False):
        tickets = directory(folder / "tickets")
        path = folder / "backlog.json"
        value = document(path)
        try:
            require(value["id"] == key, "Backlog ID mismatch")
            dag = graph(value)
            require(digest(value) == fingerprint, "Definition digest mismatch")
            require(document(folder / "graph.json") == dag, "Graph mismatch")
            names = set()
            for ticket in value["tickets"]:
                name = ticket["id"] + ".md"
                names.add(name)
                stored = read(tickets / name)
                renderings = [markdown(ticket)]
                if original and not (folder / "backlog.md").exists():
                    renderings.extend((legacy_markdown(ticket), legacy_markdown(ticket, legacy_labels=True)))
                require(any(stored == rendering.encode() for rendering in renderings), f"Ticket mismatch: {name}")
            require({p.name for p in tickets.iterdir()} == names, "Unexpected ticket files")
            required = {"backlog.json", "graph.json", "tickets"}
            allowed = required | {"backlog.md"}
            if original:
                required.add("state.json")
                allowed.update(("state.json", "revisions"))
            else:
                required.add("backlog.md")
            contents = {p.name for p in folder.iterdir()}
            require(required <= contents <= allowed, "Unexpected backlog contents")
            if "backlog.md" in contents:
                require(read(folder / "backlog.md") == overview(value, dag).encode(), "Backlog overview mismatch")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise ValueError(f"{path}: {error}") from error
        return value, dag

    def snapshot(self, key):
        folder = directory(self.base / identifier(key))
        path = folder / "state.json"
        state = document(path)
        try:
            fingerprint = state["definition_digest"]
            require(isinstance(fingerprint, str) and re.fullmatch(r"[a-f0-9]{64}", fingerprint),
                    "Invalid definition digest")
            revisions = directory(folder / "revisions")
            revision = directory(revisions / fingerprint)
            is_original = not revision.exists()
            definition, dag = self.bundle(folder if is_original else revision, key, fingerprint,
                                          original=is_original)
            execution.validate(definition, state)
        except (KeyError, ValueError, TypeError, AttributeError) as error:
            raise ValueError(f"{path}: {error}") from error
        return definition, dag, state

    def definition(self, key):
        return self.snapshot(key)[0]

    def discover(self):
        if not self.base.exists():
            return []
        return [self.snapshot(p.name) for p in sorted(self.base.iterdir()) if not p.name.startswith(".")]

    def ticket(self, definition, key):
        return markdown(next(t for t in definition["tickets"] if t["id"] == key))

    def stage_bundle(self, destination, definition, dag, state=None):
        with tempfile.TemporaryDirectory(dir=self.base, prefix=".publish-") as stage:
            bundle = Path(stage) / "bundle"
            bundle.mkdir()
            tickets = directory(bundle / "tickets", True)
            for ticket in definition["tickets"]:
                atomic(tickets / (ticket["id"] + ".md"), markdown(ticket).encode())
            atomic(bundle / "backlog.md", overview(definition, dag).encode())
            for name, value in (("backlog", definition), ("graph", dag)):
                atomic(bundle / (name + ".json"), encoded(value))
            if state is not None:
                atomic(bundle / "state.json", encoded(state))
            bundle.rename(destination)
            sync_dir(destination.parent)

    def publish(self, definition):
        dag = graph(definition)
        key = definition["id"]
        fingerprint = digest(definition)
        folder = self.base / key
        location = folder
        with self.writer():
            directory(folder)
            if not folder.exists():
                require("base_digest" not in definition, "Revision requires an existing backlog")
                validate_ticket_format(definition)
                self.stage_bundle(folder, definition, dag, execution.initial(definition))
                outcome = "created"
            else:
                current, _, state = self.snapshot(key)
                revisions = directory(folder / "revisions")
                if state["definition_digest"] == fingerprint:
                    revision = directory(revisions / fingerprint)
                    if revision.exists():
                        location = revision
                    outcome = "reused"
                else:
                    require(definition.get("base_digest") == state["definition_digest"],
                            "Definition conflict: supply the current base_digest, then validate and approve again")
                    validate_ticket_format(definition)
                    updated = execution.revise(current, definition, state)
                    directory(revisions, True)
                    sync_dir(folder)
                    location = directory(revisions / fingerprint)
                    if location.exists():
                        # A previous publication may have staged this bundle before activation.
                        self.bundle(location, key, fingerprint)
                    else:
                        self.stage_bundle(location, definition, dag)
                    atomic(folder / "state.json", encoded(updated), self.base)
                    outcome = "revised"
        locations = {t["id"]: str(location / "tickets" / (t["id"] + ".md")) for t in definition["tickets"]}
        return dict(outcome=outcome, tickets=locations)

    def update(self, key, revision, change):
        with self.writer():
            definition, _, state = self.snapshot(key)
            require(type(revision) is int and revision == state["revision"], "Stale state revision; reload")
            result = change(definition, state)
            atomic(self.base / key / "state.json", encoded(state), self.base)
            return dict(revision=state["revision"], attempt=result)
