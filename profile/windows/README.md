# Windows Profile

## Execution Host

Use WSL 2 with systemd enabled. In PowerShell, install and start the official
[Fedora WSL distribution](https://fedoraproject.org/misc/). Replace `<release>`
with the Fedora release number [chosen for both platforms](../dev-container/README.md#execution-hosts).

```powershell
wsl --install "FedoraLinux-<release>"
wsl --distribution "FedoraLinux-<release>"
```

[Configure the container host](../dev-container/host/README.md#configuration)
inside the Fedora distribution.

To restart Fedora after configuration or updates, run
`wsl --terminate "FedoraLinux-<release>"` in PowerShell, then start the
distribution again with `wsl --distribution "FedoraLinux-<release>"`.

## Windows Client

Start Fedora before connecting. Use the native Windows Podman client to
[add a remote connection](../dev-container/host/README.md#remote-podman-access)
to the Fedora user's SSH endpoint. Windows can reach WSL services through
[localhost](https://learn.microsoft.com/windows/wsl/networking#accessing-linux-networking-apps-from-windows-localhost).

Use the [VS Code connection settings](../dev-container/vscode-base/README.md#vs-code-connection)
in the native Windows client to attach to a running development container.
