# Development Container Profile

## Execution Hosts

Use the same stable Fedora release for the [macOS Tart guest](../macos/README.md#fedora-initialization)
and the [Windows WSL distribution](../windows/README.md#execution-host).
On Fedora, [configure rootless Podman](host/README.md#configuration), then
[build the image and create a Toolbx container](vscode-base/README.md#build).
[Attach to the running container from VS Code](vscode-base/README.md#vs-code-connection)
on the client.
