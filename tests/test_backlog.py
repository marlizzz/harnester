import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

from backlog import execution
from backlog.local import Local
from backlog.model import digest, graph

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

    def cli(self, *args, data=None, success=True, provider="local"):
        proc = subprocess.run([sys.executable, "-B", str(ROOT / "backlog/cli.py"), "--adapter", provider, *args],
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
        criteria = ["Observations appear in capture order.", "Each observation shows its timestamp."]
        d["tickets"][0]["acceptance"] = criteria
        review = self.cli("validate", data=d)["tickets_markdown"]
        paths = self.store.publish(d)["tickets"]
        rendered = [Path(paths[t["id"]]).read_text() for t in d["tickets"]]
        self.assertEqual(review, "\n".join(rendered))
        for ticket, section in zip(d["tickets"], rendered):
            self.assertTrue(section.startswith(f"# {ticket['id']} — {ticket['title']}\n"))
            for label in ("Objective", "Scope", "Requirements", "Acceptance Criteria", "Constraints",
                          "Dependencies", "Source Anchors", "Exclusions"):
                self.assertIn(f"\n## {label}\n", section)
        self.assertIn("## Acceptance Criteria\n\n- " + "\n- ".join(criteria) + "\n", rendered[0])

        # An approved ticket from the previous renderer remains readable and immutable on replay.
        path = Path(paths["display"])
        legacy = rendered[0].replace("## Acceptance Criteria\n", "## Acceptance\n").replace(
            "## Source Anchors\n", "## Sources\n")
        path.write_text(legacy)
        self.assertEqual(self.store.publish(d)["outcome"], "reused")
        self.assertEqual(path.read_text(), legacy)
        path.write_text(legacy.replace(criteria[0], "Changed criterion"))
        with self.assertRaisesRegex(ValueError, "Ticket mismatch"):
            self.store.definition(d["id"])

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
