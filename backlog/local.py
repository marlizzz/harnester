"""Filesystem ticket adapter. All writers serialize publication and revision checks."""
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import tempfile

from . import execution
from .model import encoded, graph, identifier, markdown, require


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

    def definition(self, key):
        folder = directory(self.base / identifier(key))
        tickets = directory(folder / "tickets")
        path = folder / "backlog.json"
        value = document(path)
        try:
            require(value["id"] == key, "Backlog ID mismatch")
            require(document(folder / "graph.json") == graph(value), "Graph mismatch")
            names = set()
            for ticket in value["tickets"]:
                name = ticket["id"] + ".md"
                names.add(name)
                stored = read(tickets / name)
                if stored != markdown(ticket).encode():
                    require(stored == markdown(ticket, legacy_labels=True).encode(), f"Ticket mismatch: {name}")
            require({p.name for p in tickets.iterdir()} == names, "Unexpected ticket files")
            require({p.name for p in folder.iterdir()} == {"backlog.json", "graph.json", "tickets", "state.json"},
                    "Unexpected backlog contents")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise ValueError(f"{path}: {error}") from error
        return value

    def state(self, definition):
        path = self.base / definition["id"] / "state.json"
        state = document(path)
        try:
            execution.validate(definition, state)
        except (KeyError, ValueError, TypeError, AttributeError) as error:
            raise ValueError(f"{path}: {error}") from error
        return state

    def discover(self):
        if not self.base.exists():
            return []
        return [self.definition(p.name) for p in sorted(self.base.iterdir()) if not p.name.startswith(".")]

    def ticket(self, definition, key):
        return markdown(next(t for t in definition["tickets"] if t["id"] == key))

    def publish(self, definition):
        dag = graph(definition)
        key = definition["id"]
        folder = self.base / key
        locations = {t["id"]: str(folder / "tickets" / (t["id"] + ".md")) for t in definition["tickets"]}
        with self.writer():
            directory(folder)
            if folder.exists():
                require(self.definition(key) == definition, f"Definition conflict: {folder}")
                self.state(definition)
                return dict(outcome="reused", tickets=locations)
            with tempfile.TemporaryDirectory(dir=self.base, prefix=".publish-") as stage:
                bundle = Path(stage) / key
                bundle.mkdir()
                tickets = directory(bundle / "tickets", True)
                for t in definition["tickets"]:
                    atomic(tickets / (t["id"] + ".md"), markdown(t).encode())
                for name, value in (("backlog", definition), ("graph", dag), ("state", execution.initial(definition))):
                    atomic(bundle / (name + ".json"), encoded(value))
                bundle.rename(folder)
                sync_dir(self.base)
        return dict(outcome="created", tickets=locations)

    def update(self, key, revision, change):
        with self.writer():
            definition = self.definition(key)
            state = self.state(definition)
            require(type(revision) is int and revision == state["revision"], "Stale state revision; reload")
            result = change(definition, state)
            atomic(self.base / key / "state.json", encoded(state), self.base)
            return dict(revision=state["revision"], attempt=result)
