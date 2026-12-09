# tab-status

Colours each terminal tab by Claude's state, with a label.

**Works only inside the cmux (Mac) or wmux (Windows) terminal.** In any other terminal the hook exits at once and does nothing.

| State | When | cmux | wmux |
| --- | --- | --- | --- |
| Running | you send a prompt, or an approved tool runs after a permission prompt | green, `RUNNING` | green pill, `RUNNING` |
| Needs your OK | a permission prompt is open | red, `NEEDS YOUR OK` | red pill, `NEEDS YOUR OK` |
| Input required | Claude's last reply ends with a question | orange, `INPUT REQUIRED` | orange pill, `INPUT REQUIRED` |
| Done | the turn ended with no question | colour and label cleared | pill cleared |

- On wmux the pill sits on the workspace of the pane Claude runs in (`wmux set-indicator`, `wmux clear-indicator`); two Claude panes in one workspace share it
- Headless `claude -p` runs are skipped
- The stop check needs a working Python (`py -3`, `python3` or `python`); with none, the tab shows done

## How it works

Command hooks in `hooks/hooks.json` call `hooks/tab-status.sh` on UserPromptSubmit, Stop, the permission-prompt Notification and PostToolUse. The script detects the terminal from `CMUX_WORKSPACE_ID` (cmux) or `WMUX_SURFACE_ID` (wmux, set in every pane it starts).

## Running the tests

`bash core/mods/tab-status/tests/test-tab-status.sh` drives the script with a fake `wmux` on PATH. Run inside a wmux pane, it also checks that the pane exports `WMUX_SURFACE_ID`.
