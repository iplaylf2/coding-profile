"""Read a Codex Stop event from stdin and send a reply notification to Feishu."""

import argparse
import json
import os
import sys
from contextlib import suppress
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

from notifications import DeliveryError, feishu
from notifications.codex import build_notification


def read_stop_event() -> dict:
    event = json.load(sys.stdin)
    if not isinstance(event, dict):
        raise TypeError("Expected a JSON object")
    return event


def read_settings(path: Path, *, dry_run: bool) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        if dry_run:
            return {}
        raise


def safe_error_message(error: Exception) -> str:
    """Keep credentials, response bodies, and reply content out of diagnostics."""
    if isinstance(error, DeliveryError):
        return str(error)
    return type(error).__name__


def log_delivery(log_path: Path, event: dict, error: str | None) -> None:
    entry = {
        "time": datetime.now(timezone.utc).isoformat(),
        "session_id": event.get("session_id"),
        "turn_id": event.get("turn_id"),
        "status": "failed" if error is not None else "sent",
    }
    if error is not None:
        entry["error"] = error
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with os.fdopen(
        os.open(log_path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600),
        "a",
        encoding="utf-8",
    ) as log:
        log.write(json.dumps(entry) + "\n")


def main(argv=None) -> int:
    codex_home = Path(os.getenv("CODEX_HOME") or "~/.codex").expanduser().resolve()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=os.getenv(
            "CODEX_NOTIFICATION_CONFIG", codex_home / "notifications.json"
        ),
        help="Host settings file (default: %(default)s)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the notification as JSON without sending it or logging delivery",
    )
    args = parser.parse_args(argv)
    event = {}
    failure = None
    try:
        event = read_stop_event()
        settings = read_settings(args.config.expanduser(), dry_run=args.dry_run)
        notification = build_notification(
            event,
            codex_home=codex_home,
            conversation_url_template=settings.get("conversation_url_template"),
        )
        if args.dry_run:
            print(json.dumps(asdict(notification), ensure_ascii=False, indent=2))
            return 0

        feishu.send(notification, **settings["feishu"])
    except Exception as error:  # noqa: BLE001 - Hook failures must not request another turn.
        failure = safe_error_message(error)
        if args.dry_run:
            print(failure, file=sys.stderr)
            return 1

    with suppress(OSError):
        log_delivery(codex_home / "hooks" / "notifications.log", event, failure)
    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
