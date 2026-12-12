# Codex Profile

When Codex finishes a reply, the [Stop hook](hooks.json) sends a Feishu
card with the workspace name, conversation title, and a plain-text preview
of the reply. The card can also link back to the conversation.

## Host Configuration

Install the packages in [`hooks/requirements.txt`](hooks/requirements.txt)
for the `python3` that Codex runs on the host (3.10 or later).

Copy [`notifications.example.json`](notifications.example.json) to
`notifications.json` in the Codex data directory (`CODEX_HOME`, normally
`~/.codex`). If you keep the copy elsewhere, set `CODEX_NOTIFICATION_CONFIG`
to its path in the hook's environment. Keep credentials and session data on
the host.

In the host copy, set `feishu.webhook_url` to your webhook URL. The example
`conversation_url_template` opens the session in VS Code using `{session_id}`.
Omit this field to disable the link.

## Check the Hook

From `profile/codex`, pass a sample event to [the hook](hooks/notify.py).
This prints the notification data before the card preview is shortened.
It sends nothing to Feishu and writes no delivery log.

```bash
echo '{"session_id":"demo","cwd":"/work/sample","last_assistant_message":"**Done**"}' |
  python3 hooks/notify.py --dry-run --config notifications.example.json
```

Omit `--config notifications.example.json` to use your host settings.
The preview can also run without a settings file. To run the
[regression tests](tests/test_notify.py) in a temporary Codex home, use
`python3 -m unittest discover -s tests` from the same directory.

## Synchronization

If you use a custom `CODEX_HOME`, set the `codex` workspace target in
[`content-hub.yaml`](content-hub.yaml) to that directory before syncing.
From `profile/codex`, use the [synchronization commands](../../README.md#synchronization)
with the `codex` workspace. After deployment, review and trust the hook in
Codex.

For delivery status, check `hooks/notifications.log` in the host's Codex data
directory.
