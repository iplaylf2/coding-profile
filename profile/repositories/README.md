# Repositories Profile

Each directory here contains VS Code settings and any tool launchers for
the repository of the same name. Run the sync commands from that profile
directory. Set `SRC_PATH` to the root of the checkout you want to update or
read from.

For example, start in `profile/repositories` and use the absolute path to
your `content-hub` checkout.

```bash
cd content-hub
export SRC_PATH=/path/to/content-hub
```

Follow the [synchronization guide](../../README.md#synchronization) with
the `src` workspace. It points to `SRC_PATH`.
