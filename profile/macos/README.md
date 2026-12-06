# macOS Profile

On an Apple Silicon Mac, use Tart to create a Fedora container host or a
macOS development guest.

## Fedora Initialization

Use the official [Fedora Cloud Base](https://fedoraproject.org/cloud/download/)
**Generic aarch64 QEMU qcow2** image for the
[shared Fedora release](../dev-container/README.md#execution-hosts). The initial
disk and cloud-init seed follow [Tart's upstream Linux image workflow](https://github.com/cirruslabs/linux-image-templates).

The macOS host requires Tart, QEMU (`qemu-img`), and cdrtools (`mkisofs`).
Copy the [NoCloud seed](tart/cloud-init/) into a local directory and configure
account access in that copy's `user-data` before booting the guest.

```bash
qemu-img convert -f qcow2 -O raw /path/to/fedora.qcow2 /path/to/fedora.raw
tart create podman-dev --linux
tart set podman-dev --disk /path/to/fedora.raw
mkisofs -output /path/to/seed.iso -volid cidata -joliet -rock /path/to/seed/
tart run podman-dev --disk /path/to/seed.iso
```

Log in using the configured credentials and wait for `cloud-init status --wait`
to finish, then apply the common
[container host configuration](../dev-container/host/README.md#configuration).

## macOS Build

The build requires Packer, Tart with [first-boot provisioning](https://github.com/openai/tart/blob/2.41.1/Sources/tart/Commands/Run.swift)
support (`--provisioning-opts`), and macOS 27 or later on both host and guest.

Supply the [template variables](tart/macos.pkr.hcl) in a local file. If you are
rebuilding a guest, stop it and preserve its workload data first. The build
replaces the existing VM and its disk.

Run Packer on the Mac from the repository root.

```bash
packer init profile/macos/tart/macos.pkr.hcl
packer build -var-file=/path/to/macos.pkrvars.hcl \
  profile/macos/tart/macos.pkr.hcl
```

## Launch Agents

Install the launch agent for the [Fedora guest](tart/podman-dev.plist) or the
[macOS guest](tart/macos-dev.plist) in `~/Library/LaunchAgents`. Use
`launchctl` on the Mac to start or restart the guest manually.
