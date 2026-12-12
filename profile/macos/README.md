# macOS Profile

On a Mac with Apple silicon, use Tart to create a [Fedora container host](#fedora-initialization)
or a [macOS development VM](#macos-build).

## Fedora Initialization

Use the official [Fedora Cloud Base](https://fedoraproject.org/cloud/download/)
**Generic aarch64 QEMU qcow2** image for the
[shared Fedora release](../dev-container/README.md#execution-hosts). The initial
disk and cloud-init seed follow [Tart's upstream Linux image workflow](https://github.com/cirruslabs/linux-image-templates).

Install Tart, QEMU (`qemu-img`), and cdrtools (`mkisofs`) on the Mac.
Copy the [NoCloud seed](tart/cloud-init/) to a local directory. In that
copy's `user-data`, configure access for a non-root user with sudo privileges.
Use the directory as `/path/to/seed/` below.

```bash
qemu-img convert -f qcow2 -O raw /path/to/fedora.qcow2 /path/to/fedora.raw
tart create podman-dev --linux
tart set podman-dev --disk /path/to/fedora.raw
mkisofs -output /path/to/seed.iso -volid cidata -joliet -rock /path/to/seed/
tart run podman-dev --disk /path/to/seed.iso
```

In the `podman-dev` VM, sign in as that user and run `cloud-init status --wait`.
When it finishes, apply the common
[container host configuration](../dev-container/host/README.md#configuration).

## macOS Build

The build requires Packer, Tart with [first-boot provisioning](https://github.com/openai/tart/blob/2.41.1/Sources/tart/Commands/Run.swift)
support (`--provisioning-opts`), and macOS 27 or later on both host and guest.

Set [`bootstrap_password`](tart/macos.pkr.hcl) in a local Packer variable file.
This remains the password for the guest's `admin` account after the build.

**Rebuilding replaces the `macos-dev` VM and its disk.** If it already exists,
stop it and back up its data first. Run Packer on the Mac from the repository
root.

```bash
packer init profile/macos/tart/macos.pkr.hcl
packer build -var-file=/path/to/macos.pkrvars.hcl \
  profile/macos/tart/macos.pkr.hcl
```

## Launch Agents

Install the launch agent for [Fedora (`podman-dev`)](tart/podman-dev.plist)
or [macOS (`macos-dev`)](tart/macos-dev.plist) in `~/Library/LaunchAgents`.
Check that the Tart path in the file matches your installation. Use
`launchctl` on the Mac to start or restart the guest manually.
