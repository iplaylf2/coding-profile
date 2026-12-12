# Windows Profile

## Execution Host

Use WSL 2 with systemd enabled. Replace `<release>` throughout this guide
with the number of your [chosen Fedora release](../dev-container/README.md#execution-hosts).
In PowerShell, install and start the official
[Fedora WSL distribution](https://fedoraproject.org/misc/).

```powershell
wsl --install "FedoraLinux-<release>"
wsl --distribution "FedoraLinux-<release>"
```

Inside Fedora, [configure the container host](../dev-container/host/README.md#configuration).

### Restart Fedora

When configuration or updates require a restart, return to PowerShell and
restart the distribution.

```powershell
wsl --terminate "FedoraLinux-<release>"
wsl --distribution "FedoraLinux-<release>"
```

After the first restart, [build the image and create a Toolbx container](../dev-container/vscode-base/README.md#build)
in Fedora.

## Windows Client

Start Fedora before connecting. Use the native Windows Podman client to
[add a remote connection](../dev-container/host/README.md#remote-podman-access)
to the Fedora user's SSH endpoint. Windows can reach WSL services through
[localhost](https://learn.microsoft.com/windows/wsl/networking#accessing-linux-networking-apps-from-windows-localhost).

Use the [VS Code connection settings](../dev-container/vscode-base/README.md#vs-code-connection)
in the native Windows client to attach to a running development container.
