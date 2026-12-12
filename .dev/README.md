# Formatting

Install [aqua](https://aquaproj.github.io/docs/install/) and put it on `PATH`.
From the repository root, enter `.dev` and install the pinned versions of
Task and Oxfmt on first use.

```bash
cd .dev
aqua exec -- task init
```

Check formatting from `.dev`.

```bash
aqua exec -- task check
```

To apply formatting, run `aqua exec -- task format` in the same directory.
