# Container Host

## Configuration

On the Fedora host, use the non-root account that will run Podman and Toolbx.
This account needs sudo access and a checkout of this repository on Fedora.
Run the playbook from the checkout's root, outside development containers.

```bash
sudo dnf install ansible-core
ansible-playbook --connection=local --inventory localhost, \
  profile/dev-container/host/playbook.yml
```

Add `--ask-become-pass` when sudo requires a password. Reapply the playbook after
configuration changes. Restart the host after the first application or changes
to the memory policy.

On the configured host, [build the image and create a Toolbx container](../vscode-base/README.md#build).

## Remote Podman Access

Configure SSH access for the container user and run `id -u` on the execution
host to obtain that user's UID. On the client, install the Podman CLI and add
a connection using the Fedora user's reachable SSH endpoint.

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
