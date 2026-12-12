"""Build notifications from Codex Stop events."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path
from urllib.parse import quote

from . import Notification
from .text import markdown_text


def _clean_title(value: object) -> str | None:
    if isinstance(value, str):
        return " ".join(value.split()) or None
    return None


def _indexed_title(codex_home: Path, session_id: str) -> str | None:
    """Keep the last usable name, including user renames."""
    title = None
    try:
        with (codex_home / "session_index.jsonl").open("rb") as index:
            for line in index:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                if isinstance(entry, dict) and entry.get("id") == session_id:
                    title = _clean_title(entry.get("thread_name")) or title
    except OSError:
        pass
    return title


def _database_title(codex_home: Path, session_id: str) -> str | None:
    databases = {}
    for path in codex_home.glob("state_*.sqlite"):
        version = path.stem.removeprefix("state_")
        if version.isdecimal():
            databases[int(version)] = path
    if not databases:
        return None

    database = databases[max(databases)]
    try:
        with closing(
            sqlite3.connect(database.as_uri() + "?mode=ro", uri=True, timeout=1)
        ) as db:
            row = db.execute(
                "SELECT title FROM threads WHERE id = ?", (session_id,)
            ).fetchone()
    except sqlite3.Error:
        return None
    return _clean_title(row[0]) if row else None


def build_notification(
    event: dict,
    *,
    codex_home: Path,
    conversation_url_template: str | None = None,
) -> Notification:
    """Combine the reply payload with the local conversation title."""
    session_id = event["session_id"]
    title = (
        _indexed_title(codex_home, session_id)
        or _database_title(codex_home, session_id)
        or session_id
    )
    cwd = event["cwd"]
    workspace = Path(cwd).name or cwd
    reply = event.get("last_assistant_message")
    text = markdown_text(reply) if reply is not None else ""
    url = (
        conversation_url_template.format(session_id=quote(session_id, safe=""))
        if conversation_url_template
        else None
    )
    return Notification(
        source="Codex",
        session_id=session_id,
        turn_id=event.get("turn_id"),
        workspace=" ".join(workspace.split()),
        title=title,
        text=text,
        url=url,
    )
