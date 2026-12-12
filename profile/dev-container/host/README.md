# Container Host

## Configuration

The [playbook](playbook.yml) enables SSH and the rootless Podman socket,
configures memory pressure handling, and schedules [image cleanup](#maintenance).

On Fedora, sign in as the non-root user who will run Podman and Toolbx.
This user needs sudo access and a checkout of this repository. Run the
following commands from the checkout's root, outside any container. If
sudo requires a password, add `--ask-become-pass` to `ansible-playbook`.

```bash
sudo dnf install ansible-core
ansible-playbook --connection=local --inventory localhost, \
  profile/dev-container/host/playbook.yml
```

Reapply the playbook after configuration changes. Restart Fedora after
the first run or a change to the memory policy. On Windows,
[restart the WSL distribution](../../windows/README.md#restart-fedora).

On the configured host, [build the image and create a Toolbx container](../vscode-base/README.md#build).

## Remote Podman Access

On Fedora, configure SSH access for the user who owns the container. Run
`id -u` as that user to get the UID for the Podman socket path.

On the client, install the Podman CLI. Substitute the Fedora username, SSH
host and optional port, and UID below. This sets `fedora` as the client's
default Podman connection.

```text
podman system connection add --default fedora "ssh://<user>@<ssh-endpoint>/run/user/<uid>/podman/podman.sock"
```

Continue with the [VS Code connection settings](../vscode-base/README.md#vs-code-connection)
to attach to a container.

## Maintenance

The host playbook enables a [daily user timer](systemd/user/podman-image-cache.timer)
for the rootless Podman image cache. The [service](systemd/user/podman-image-cache.service)
removes untagged local images created more than seven days ago that carry the
`io.buildah.version` label. It keeps images referenced by containers or other
images.

Update the installed system in place.

```bash
sudo dnf upgrade --refresh
```

Restart the execution host when required by updated system components. Use
Fedora's [release upgrade procedure](https://docs.fedoraproject.org/en-US/quick-docs/upgrading-fedora-offline/)
for Fedora release upgrades.
