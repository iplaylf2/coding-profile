# Codex Profile

The hook sends a Feishu notification when Codex finishes a reply.

## Host Configuration

Install the packages in [`hooks/requirements.txt`](hooks/requirements.txt) for
the host's `python3` (3.10 or later). Keep credentials and session data on
the host.

Copy [`notifications.example.json`](notifications.example.json) to
`notifications.json` in the Codex data directory (`CODEX_HOME`, normally
`~/.codex`). In the copy, replace the example webhook URL with your Feishu
webhook URL. Omit `conversation_url_template` to disable the conversation
link. If you store the file elsewhere, set `CODEX_NOTIFICATION_CONFIG` to
its path in the hook's environment.

## Synchronization

If you use a custom `CODEX_HOME`, set the `codex` workspace target in
[`content-hub.yaml`](content-hub.yaml) to that directory before syncing.
From this directory, use the [synchronization commands](../../README.md#synchronization)
with the `codex` workspace to deploy the hook or adopt host edits. After
deployment, review and trust the hook in Codex.

If a notification fails, check `hooks/notifications.log` in the host's
Codex data directory.
