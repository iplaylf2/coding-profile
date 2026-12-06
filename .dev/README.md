# Development Tooling

Install [aqua](https://aquaproj.github.io/docs/install/) and put it on `PATH`.
The formatting and spelling checks use aqua so they can run on Linux, macOS,
and Windows without a preinstalled script runtime.

From the repository root, enter `.dev` and initialize the tools on first use.

```bash
cd .dev
aqua exec -- task init
```

Run the checks from `.dev`.

```bash
aqua exec -- task check
```

To apply formatting, run `aqua exec -- task format` in the same directory.
