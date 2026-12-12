# Development Container Profile

VS Code runs on the client. A Fedora host runs rootless Podman and the
Toolbx development container.

## Execution Hosts

Install a stable Fedora release in [Tart on macOS](../macos/README.md#fedora-initialization)
or [WSL on Windows](../windows/README.md#execution-host). If you use both
platforms, choose the same release for both.

1. On Fedora, [configure the host](host/README.md#configuration), then
   [build the image and create a Toolbx container](vscode-base/README.md#build).
2. On the client, [connect to Podman over SSH](host/README.md#remote-podman-access)
   if Fedora runs remotely, then [attach VS Code to the container](vscode-base/README.md#vs-code-connection).
