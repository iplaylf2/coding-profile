# Repositories Profile

Each child directory holds the workspace assets for the repository with that
name. For example, to synchronize a `content-hub` checkout, start in
`profile/repositories` and set `SRC_PATH` to the path of that checkout.

```bash
cd content-hub
export SRC_PATH=/path/to/content-hub
```

From the selected directory, follow the [synchronization guide](../../README.md#synchronization)
using the `src` workspace.
