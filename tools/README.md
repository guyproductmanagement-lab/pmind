# Tools

For whoever publishes pmind; not part of a brain (`deploy.sh` removes this folder).

| Script | Does |
| --- | --- |
| `publish.sh [plugin repo]` | Publishes pmind and then the plugin in one run: copies new local commits onto the public history (never the local history), leak scans the added lines, pushes, rebuilds the plugin repo with `plugin_copy.sh` and pushes it |
| `plugin_copy.sh <plugin repo>` | Builds the pmind plugin repo (Cowork and the desktop app) from `brain/` as committed: the copy, the plugin files in `brain/core/installer/plugin/`, one marketplace file at the root |
