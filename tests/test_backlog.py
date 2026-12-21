import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from backlog import execution, local
from backlog.local import Local
from backlog.model import digest, graph, legacy_markdown

ROOT = Path(__file__).resolve().parents[1]


def candidate():
    tickets = []
    for key, parents in (("display", ["capture"]), ("audit", []), ("capture", [])):
        tickets.append(dict(id=key, title=key.title(), group="Observations", objective="Expose " + key,
                            context="Operators review observations.", scope=key, requirements=[key],
                            acceptance=["An operator can verify " + key], constraints=[], sources=["§ " + key],
                            dependencies=parents, exclusions=[]))
    return dict(version=1, id="observations", title="Observations", strategy="Hybrid feature-based",
                rationale="Group operator actions", granularity="Standard", tickets=tickets,
                recommended=[["capture", "audit", "Establish terminology"]],
                conflicts=[["audit", "capture", "Shared event format"]])


class BacklogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.store = Local(self.root)
        self.definition = candidate()

    def cli(self, *args, data=None, success=True, provider=None, settings=None):
        selection = []
        if provider is not None:
            selection = ["--adapter", provider]
        if settings is not None:
            selection = ["--settings", json.dumps(settings)]
        proc = subprocess.run([sys.executable, "-B", str(ROOT / "backlog/cli.py"), *selection, *args],
                              cwd=self.root, input=json.dumps(data), text=True, capture_output=True)
        if not success:
            self.assertNotEqual(proc.returncode, 0)
            return proc.stderr
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_graph_review_before_publication(self):
        result = self.cli("validate", data=self.definition)
        self.assertEqual(result["graph"]["waves"], [["audit", "capture"], ["display"]])
        self.assertEqual(result["graph"]["conflicts"], self.definition["conflicts"])
        self.assertEqual(result["graph"]["hard"], [["capture", "display"]])
        self.cli("publish", "--approved", "different", data=self.definition, success=False)
        self.cli("discover", provider="missing", success=False)
        self.assertFalse(self.store.home.exists())

    def test_review_includes_each_complete_published_ticket(self):
        d = self.definition
        criteria = ["Observations appear in capture order.",
                    "Each observation shows its timestamp\nin the viewer's time zone."]
        d["tickets"][0]["acceptance"] = criteria
        review = self.cli("validate", data=d)["tickets_markdown"]
        paths = self.store.publish(d)["tickets"]
        rendered = [Path(paths[t["id"]]).read_text() for t in d["tickets"]]
        self.assertEqual(review, "\n".join(rendered))
        for ticket, section in zip(d["tickets"], rendered):
            self.assertTrue(section.startswith(f"# [{ticket['id']}] {ticket['title']}\n"))
            for label in ("Description", "Scope", "Out of Scope", "Requirements", "Acceptance Criteria",
                          "Constraints", "Relevant Files", "Dependencies", "Source References"):
                self.assertIn(f"\n## {label}\n", section)
        self.assertIn("## Acceptance Criteria\n\n- Observations appear in capture order.\n"
                      "- Each observation shows its timestamp\n  in the viewer's time zone.\n", rendered[0])

        # An approved ticket from the previous renderer remains readable and immutable on replay.
        path = Path(paths["display"])
        path.parents[1].joinpath("backlog.md").unlink()
        for ticket in d["tickets"]:
            Path(paths[ticket["id"]]).write_text(legacy_markdown(ticket))
        legacy = legacy_markdown(d["tickets"][0], legacy_labels=True)
        path.write_text(legacy)
        self.assertEqual(self.store.publish(d)["outcome"], "reused")
        self.assertEqual(path.read_text(), legacy)
        path.write_text(legacy.replace(criteria[0], "Changed criterion"))
        with self.assertRaisesRegex(ValueError, "Ticket mismatch"):
            self.store.definition(d["id"])

    def test_validate_rejects_malformed_ticket_structure_without_writing(self):
        cases = (
            ("title", "Display\r\n## Scope", "title must fit on one line"),
            ("acceptance", "One observation appears.", "invalid acceptance"),
            ("acceptance", [], "empty acceptance"),
            ("acceptance", ["   "], "invalid acceptance"),
            ("acceptance", ["- One observation appears."], "acceptance entry 1 contains a Markdown list marker"),
            ("acceptance", ["Observations appear.\n  2) Timestamps appear."],
             "acceptance entry 1 contains a Markdown list marker"),
        )
        for field, value, message in cases:
            with self.subTest(field=field, value=value):
                definition = candidate()
                definition["tickets"][0][field] = value
                self.assertIn(message, self.cli("validate", data=definition, success=False))
        self.assertFalse(self.store.home.exists())

    def test_publish_checks_ticket_format_and_preserves_legacy_replay(self):
        definition = self.definition
        key = definition["id"]
        definition["tickets"][0]["acceptance"] = ["- One observation appears."]
        args = ("publish", "--approved", digest(definition))
        self.assertIn("Markdown list marker", self.cli(*args, data=definition, success=False))
        self.assertFalse((self.store.base / key).exists())

        # Simulate a bundle published before the format check existed.
        with patch.object(local, "validate_ticket_format"):
            published = self.store.publish(definition)
        path = Path(published["tickets"]["display"])
        original = path.read_bytes()
        self.assertEqual(self.cli(*args, data=definition)["outcome"], "reused")
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(self.cli("show", key)["definition"], definition)

        proposed = copy.deepcopy(definition)
        proposed["base_digest"] = digest(definition)
        proposed["tickets"][0]["acceptance"] = ["1. One observation appears."]
        self.assertIn("Markdown list marker", self.cli("publish", "--approved", digest(proposed),
                                                       data=proposed, success=False))
        self.assertEqual(self.cli("show", key)["definition"], definition)

    def test_adapter_settings_context_and_read_only_validation(self):
        definition = self.definition
        project_reference = "AGENTS.md § Dependency rules"
        definition["shared"] = {"requirements": ["Keep records for 30 days."],
                                "constraints": ["Offline operation."], "sources": ["spec.md § Records"],
                                "engineering_instructions": [project_reference]}
        definition["tickets"][0]["relevant_files"] = ["ui.py"]
        settings = {"workflow": {"max_plan_revisions": 1}, "tickets": {"adapter": "local"}}
        review = self.cli("validate", data=definition, settings=settings)
        self.assertIn("Keep records for 30 days.", review["backlog_markdown"])
        self.assertIn(project_reference, review["backlog_markdown"])
        self.assertFalse(self.store.home.exists())
        key = definition["id"]
        result = self.cli("publish", "--approved", review["digest"], data=definition, settings=settings)
        folder = Path(result["tickets"]["display"]).parents[1]
        before = {path: path.read_bytes() for path in folder.rglob("*") if path.is_file()}
        self.assertEqual(json.loads(before[folder / "graph.json"]), review["graph"])
        self.assertIn(b"spec.md", before[folder / "backlog.md"])
        self.assertIn("pending", self.cli("show", key)["backlog_markdown"])
        context = self.cli("context", key, "display", settings=settings)
        self.assertEqual(context["shared"], definition["shared"])
        self.assertEqual(context["provider"], "local")
        self.assertEqual(context["unmet"], ["capture"])
        self.assertFalse(context["eligible"])
        self.assertEqual(context["state"]["status"], "pending")
        self.assertEqual(context["ticket_markdown"], Path(result["tickets"]["display"]).read_text())
        self.assertIn("- ui.py", context["ticket_markdown"])
        self.assertNotIn(project_reference, context["ticket_markdown"])
        self.assertIn("tickets.adapter", self.cli("context", key, "display", success=False,
                                                  settings={"tickets": {"adapter": "unconfigured"}}))
        for malformed in ({"tickets": None}, {"tickets": {"adapter": True}}):
            self.cli("discover", success=False, settings=malformed)
        for path, contents in before.items():
            self.assertEqual(path.read_bytes(), contents)

    def test_revision_requires_exact_approval_and_preserves_attempts(self):
        original = self.definition
        key = original["id"]
        self.store.publish(original)
        attempt = self.cli("update", key, "audit", "claim", data={"revision": 0})["attempt"]
        edited = copy.deepcopy(original)
        edited["base_digest"] = digest(original)
        edited["tickets"][0]["acceptance"] = ["Operators see the latest observation."]
        reviewed_digest = self.cli("validate", data=edited)["digest"]
        self.assertIn("active execution", self.cli("publish", "--approved", reviewed_digest,
                                                   data=edited, success=False))
        self.cli("update", key, "audit", "failed",
                 data=dict(revision=1, owner=attempt["owner"], reason="Fixture unavailable"))
        before = self.cli("show", key)["state"]
        edited["title"] += " (edited)"
        self.assertIn("Approval digest", self.cli("publish", "--approved", reviewed_digest,
                                                  data=edited, success=False))
        self.assertEqual(self.cli("show", key)["state"], before)
        new_ticket = copy.deepcopy(edited["tickets"][0])
        new_ticket.update(id="export", title="Export", dependencies=["capture"])
        edited["tickets"].append(new_ticket)
        reviewed_digest = self.cli("validate", data=edited)["digest"]
        result = self.cli("publish", "--approved", reviewed_digest, data=edited)
        self.assertEqual(result["outcome"], "revised")
        self.assertEqual(set(result["tickets"]), {"display", "audit", "capture", "export"})
        self.assertTrue(all(Path(path).is_file() for path in result["tickets"].values()))
        after = self.cli("show", key)
        self.assertEqual(after["state"]["tickets"]["audit"], before["tickets"]["audit"])
        self.assertEqual(after["state"]["tickets"]["export"], {"status": "pending", "attempts": []})
        self.assertEqual(after["state"]["revision"], before["revision"] + 1)
        self.assertEqual(after["graph"], graph(edited))
        self.assertEqual(self.cli("publish", "--approved", reviewed_digest, data=edited)["outcome"], "reused")
        self.assertIn("Definition conflict", self.cli("publish", "--approved", digest(original),
                                                      data=original, success=False))
        self.cli("update", key, "capture", "claim", data={"revision": before["revision"]}, success=False)
        edited["base_digest"] = reviewed_digest
        edited["tickets"][1]["acceptance"] = ["Audit logs include a timestamp."]
        self.assertIn("attempted ticket", self.cli("publish", "--approved", digest(edited),
                                                   data=edited, success=False))
        self.assertEqual(self.cli("show", key)["state"], after["state"])

    def test_interrupted_revision_can_be_replayed(self):
        original = self.definition
        key = original["id"]
        self.store.publish(original)
        edited = copy.deepcopy(original)
        edited.update(base_digest=digest(original), title="Updated observations")
        atomic = local.atomic

        def interrupted(path, content, staging=None):
            if path.name == "state.json":
                raise OSError("interrupted before activation")
            atomic(path, content, staging)

        with patch.object(local, "atomic", interrupted), self.assertRaisesRegex(OSError, "interrupted"):
            self.store.publish(edited)
        self.assertEqual(self.store.definition(key), original)
        self.assertEqual(self.cli("show", key)["state"]["revision"], 0)
        with ThreadPoolExecutor(2) as pool:
            outcomes = list(pool.map(lambda _: self.store.publish(edited)["outcome"], range(2)))
        self.assertCountEqual(outcomes, ["revised", "reused"])

    def test_concurrent_state_claims_share_one_revision(self):
        self.store.publish(self.definition)

        def claim(key):
            try:
                self.store.update(self.definition["id"], 0, lambda definition, state:
                                  execution.transition(definition, state, key, "claim", {}))
                return "claimed"
            except ValueError as error:
                return str(error)

        with ThreadPoolExecutor(2) as pool:
            outcomes = list(pool.map(claim, ("capture", "audit")))
        self.assertCountEqual(outcomes, ["claimed", "Stale state revision; reload"])
        self.assertEqual(self.cli("show", self.definition["id"])["state"]["revision"], 1)

    def test_invalid_graph_and_ticket(self):
        for field, value in (("dependencies", ["unknown"]), ("dependencies", ["display"]),
                             ("id", "../escape"), ("sources", []), ("id", "capture")):
            with self.subTest(field=field, value=value):
                d = candidate()
                d["tickets"][0][field] = value
                with self.assertRaises(ValueError):
                    graph(d)

    def test_publication_replay_and_selection(self):
        self.assertEqual(self.cli("discover"), [])
        with ThreadPoolExecutor(2) as pool:
            outcomes = list(pool.map(lambda _: self.store.publish(self.definition)["outcome"], range(2)))
        self.assertCountEqual(outcomes, ["created", "reused"])
        d = copy.deepcopy(self.definition)
        d["title"] += " (edited)"
        with self.assertRaises(ValueError):
            self.store.publish(d)
        d["id"] = "other"
        self.store.publish(d)
        self.assertEqual(len(self.cli("discover")), 2)
        self.assertEqual(len(self.cli("discover", "audit")), 2)
        self.assertEqual(self.cli("discover", "other")[0]["backlog"], "other")
        self.assertEqual(self.cli("show", "other")["progress"]["next"], "capture")

    def test_unsafe_and_corrupt_artifacts(self):
        self.store.home.symlink_to(self.root)
        with self.assertRaises(ValueError):
            Local(self.root)
        self.store.home.unlink()
        self.store.publish(self.definition)
        path = self.store.base / "observations/state.json"
        path.write_text("{bad")
        with self.assertRaisesRegex(ValueError, "state.json"):
            self.store.publish(self.definition)
        self.assertEqual(path.read_text(), "{bad")
        path.unlink()
        path.symlink_to(self.root / "absent")
        with self.assertRaisesRegex(ValueError, "state.json"):
            self.store.publish(self.definition)

    def test_failure_retry_and_independent_work(self):
        s = execution.initial(self.definition)
        def event(k, e, **data):
            return execution.transition(self.definition, s, k, e, data)
        with self.assertRaises(ValueError):
            event("display", "claim")
        a = event("capture", "claim")
        with self.assertRaises(ValueError):
            event("audit", "claim")
        event("capture", "failed", owner=a["owner"], reason="Source missing")
        info = execution.progress(self.definition, s)
        self.assertEqual(info["eligible"], ["audit"])
        self.assertEqual(info["unmet"]["display"], ["capture"])
        with self.assertRaises(ValueError):
            event("capture", "claim")
        self.assertNotEqual(event("capture", "retry")["execution_id"], a["execution_id"])

    def test_execution_across_cleanup_and_approval_boundaries(self):
        d = self.definition
        self.cli("publish", "--approved", digest(d), data=d)
        key = d["id"]
        rev = 0
        owner = None

        def update(event, success=True, **extra):
            nonlocal rev, owner
            result = self.cli("update", key, "capture", event, success=success,
                              data=dict(revision=rev, owner=owner, **extra))
            if success:
                rev = result["revision"]
                owner = result["attempt"]["owner"]
                return result["attempt"]

        attempt = update("claim")
        update("claim", False)
        self.cli("update", key, "audit", "claim", data={"revision": 0}, success=False)
        update("start", False)
        folder = self.store.home / "tasks" / attempt["execution_id"]
        folder.mkdir(parents=True)
        task = dict(task_id=folder.name, backlog=dict(provider="local", backlog_id=key, ticket_id="capture"),
                    status="in_progress", workflow=dict(blockers=[], completed_steps=["dev", "review", "resolve"]), resources=[],
                    cleanup=dict(status="pending", errors=[]))
        path = folder / "task-state.json"
        path.write_text(json.dumps(task))
        update("start")
        task["status"] = "awaiting_approval"
        path.write_text(json.dumps(task))
        update("await")
        old_owner = owner
        self.assertEqual(update("takeover")["execution_id"], folder.name)
        self.assertNotEqual(old_owner, owner)
        self.cli("update", key, "capture", "approve", data=dict(revision=rev, owner=old_owner), success=False)
        update("approve", False)
        task["status"] = "in_progress"
        path.write_text(json.dumps(task))
        update("approve")
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=t@example.org",
                        "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "verified"],
                       cwd=self.root, check=True)
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        update("verify", commits=[commit], verification="Acceptance checks passed")
        update("verify", False, commits=[commit], verification="Acceptance checks passed")
        update("receipt", False)
        task["cleanup"]["status"] = "completed"
        path.write_text(json.dumps(task))
        update("receipt")
        update("complete", False)
        path.unlink()
        folder.rmdir()
        self.assertEqual(self.cli("show", key)["state"]["tickets"]["capture"]["attempts"][-1]["phase"], "released")
        update("complete")
        update("claim", False)
        self.assertEqual(self.store.publish(d)["outcome"], "reused")
        final = self.cli("show", key)
        self.assertEqual(final["progress"]["eligible"], ["display", "audit"])
        self.assertEqual(final["progress"]["counts"]["completed"], 1)
        self.assertEqual(final["state"]["tickets"]["capture"]["attempts"][0]["commits"], [commit])
        self.assertTrue((self.store.base / key / "tickets/capture.md").is_file())
        edited = copy.deepcopy(d)
        edited.update(base_digest=digest(d), title="Updated observations")
        self.cli("publish", "--approved", digest(edited), data=edited)
        after = self.cli("context", key, "capture")
        self.assertEqual(after["state"], final["state"]["tickets"]["capture"])
        self.assertTrue(self.cli("context", key, "display")["eligible"])

    def test_existing_task_and_partial_destination_preserved(self):
        legacy = self.store.home / "tasks" / "audit" / "plan.md"
        legacy.parent.mkdir(parents=True)
        legacy.write_text("Existing standalone task plan")
        bundle = self.store.base / self.definition["id"]
        bundle.mkdir(parents=True)
        existing = bundle / "tickets"
        existing.write_text("User file")
        with self.assertRaises(ValueError):
            self.store.publish(self.definition)
        self.assertEqual(existing.read_text(), "User file")
        self.assertEqual(legacy.read_text(), "Existing standalone task plan")

    def test_soft_cycle_does_not_deadlock_and_conflicts_are_symmetric(self):
        d = self.definition
        d["recommended"].append(["audit", "capture", "Shared review"])
        graph(d)
        info = execution.progress(d, execution.initial(d))
        self.assertEqual(info["eligible"], ["audit", "capture"])
        d["conflicts"].append(["capture", "audit", "Duplicate"])
        with self.assertRaises(ValueError):
            graph(d)

    def test_install_both_runtimes_twice(self):
        env = dict(os.environ, HOME=str(self.root), CLAUDE_CONFIG_DIR=str(self.root / ".claude"))
        for _ in range(2):
            subprocess.run(["sh", str(ROOT / "install.sh")], env=env, check=True, capture_output=True)
        for directory in (".claude", ".agents"):
            link = self.root / directory / "skills/hst-decompose"
            self.assertEqual(link.resolve(), ROOT / "skills/hst-decompose")
