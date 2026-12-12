"""Exercise the Stop hook with a temporary Codex home and no webhook."""

import json
import os
import sqlite3
import subprocess
import sys
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

HOOK = Path(__file__).resolve().parents[1] / "hooks" / "notify.py"


class NotificationTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.log = self.home / "hooks" / "notifications.log"
        self.index = self.home / "session_index.jsonl"
        self.event = {"session_id": "abc", "cwd": "/work/project"}

    def run_hook(self, event, *args):
        result = subprocess.run(
            [sys.executable, str(HOOK), *args],
            env={
                **os.environ,
                "CODEX_HOME": str(self.home),
                "CODEX_NOTIFICATION_CONFIG": str(self.home / "notifications.json"),
            },
            input=json.dumps(event),
            text=True,
            capture_output=True,
            check=True,
        )
        self.assertEqual(result.stderr, "")
        return json.loads(result.stdout)

    def add_database(self, version, title):
        with closing(sqlite3.connect(self.home / f"state_{version}.sqlite")) as db:
            db.execute("CREATE TABLE threads (id TEXT, title TEXT)")
            db.execute("INSERT INTO threads VALUES ('abc', ?)", (title,))
            db.commit()

    def test_last_valid_rename_takes_precedence_over_database(self):
        self.add_database(2, "Original")
        self.index.write_bytes(
            b'{"id":"abc","thread_name":"First"}\n'
            b"{}\nnull\n{broken\n\xff\n"
            b'{"id":"abc","thread_name":" New  title "}\n'
            b'{"id":"abc","thread_name":" "}\n'
            b'{"id":"other","thread_name":"Other"}\n'
        )
        self.assertEqual(self.run_hook(self.event, "--dry-run")["title"], "New title")

    def test_database_versions_are_numeric(self):
        self.add_database(2, "Old")
        self.add_database(10, "Current")
        (self.home / "state_backup.sqlite").touch()
        self.assertEqual(self.run_hook(self.event, "--dry-run")["title"], "Current")

    def test_preview_without_local_metadata_or_settings(self):
        self.event["last_assistant_message"] = (
            "<details><summary>A</summary>B</details>"
        )
        preview = self.run_hook(self.event, "--dry-run")
        self.assertEqual(preview["title"], "abc")
        self.assertEqual(preview["text"], "A\nB")
        self.assertFalse(self.log.exists())

    def test_invalid_event_logs_failure_without_requesting_another_turn(self):
        self.assertEqual(self.run_hook([]), {})
        entry = json.loads(self.log.read_text(encoding="utf-8"))
        self.assertEqual(entry["status"], "failed")
        self.assertIsNone(entry["session_id"])

    def test_missing_settings_log_ids_without_reply_content(self):
        self.event.update(turn_id="turn-1", last_assistant_message="Private reply")
        self.assertEqual(self.run_hook(self.event), {})
        log = self.log.read_text(encoding="utf-8")
        self.assertNotIn("Private reply", log)
        entry = json.loads(log)
        self.assertEqual(entry["status"], "failed")
        self.assertEqual(entry["session_id"], "abc")
        self.assertEqual(entry["turn_id"], "turn-1")
