# VS Code Base Image

## Build

Build from the repository root on the Fedora execution host, outside
development containers, as the non-root user who runs Podman and Toolbx.

```bash
podman build \
  --build-arg DEV_HOME="$(realpath "${HOME}")" \
  --build-arg DEV_UID="$(id -u)" \
  --build-arg DEV_GID="$(id -g)" \
  --tag localhost/vscode-base:latest \
  profile/dev-container/vscode-base
```

Add `--pull=always --no-cache` to refresh the base image and installed tools.

## Container

Toolbx shares the Fedora user's home directory, so projects stored there are
available inside the container. On Fedora, create a container (here named
`vscode-dev`) and enter it once to initialize the Toolbx user.

```bash
toolbox create --image localhost/vscode-base:latest vscode-dev
toolbox enter vscode-dev
```

## VS Code Connection

If VS Code runs outside the Fedora host, make sure the client's
[default Podman connection](../host/README.md#remote-podman-access) points to that host.
For a Linux client connecting to a remote host, set
[`CONTAINER_CONNECTION`](https://docs.podman.io/en/latest/markdown/podman.1.html#container-connection)
to that connection's name in the VS Code process's environment.

On the client, install the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
and set `dev.containers.dockerPath` to `podman` in VS Code user settings.

Run **Dev Containers: Attach to Running Container...** and select the
container you created. Then run **Dev Containers: Open Container Configuration File**.
Set `remoteUser` to the Fedora username that owns the container.

```json
{
  "remoteUser": "<execution-host-username>",
  "settings": {
    "remote.autoForwardPortsSource": "hybrid"
  }
}
```

Reconnect after changing `remoteUser`.

[Toolbx shares the host's network and process namespaces](https://github.com/containers/toolbox/blob/main/src/cmd/create.go#L421).
The [`hybrid` setting](https://github.com/microsoft/vscode/blob/main/src/vs/workbench/contrib/remote/common/remote.contribution.ts)
reduces automatic forwarding of unrelated host services. Services without
matching terminal or debug output may need manual forwarding in the Ports view.

## Tool Maintenance

Run updates inside the container without `sudo`.

```bash
pnpm self-update
pnpm runtime set node latest --global
uv self update
```

Add tools in the [Containerfile](Containerfile) under `/opt/devtools/<tool>`,
expose them through `PATH`, and make them writable with
[make-devtool-mutable](make-devtool-mutable).
