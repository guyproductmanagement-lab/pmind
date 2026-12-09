# agents-pane

A side pane, Waiting on you · Agents: what waits on you from the brain's waiting list, ranked, and every agent launched in this session.

- Agents: status (`run`, `done`, `fail`), agent type, goal and elapsed time. Running agents first, newest first, then finished ones, the most recently ended first; finished rows fill what is left of 15
- Waiting on you: the open numbered items of the file at config `paths.waitingList`, newest date first, then by rank. Items under a Handed off, Resolved or Dropped section, and items that open with Parked or Closed, are left out
- The pane opens once by itself: at session start when items wait, or at the first agent launch. `/agents`, `/agents-pane` and `/open` (`/waiting` where `/open` is taken) open it again
- A band above the prompt shows each running agent in its type's colour, at most 6 rows, then "+N more"
- Each Agent row in the transcript gets a bar in its type's colour. Colours come from config `agentColors` (`{ type: colour name }`), then from the `color:` line of `~/.claude/agents/*.md`, which wins

## Checks on the waiting list

After a Write, Edit or MultiEdit of the waiting list, the mod adds a warning after the tool's result. It never blocks. Each warning names its rule from config `checks.<id>.rule` and logs one line to the fire log (`core/mods/shared/fires.ts`).

| Check id | Warns when |
| --- | --- |
| `open-items-label` | a new item does not open with a `[short ask, who]` label |
| `open-items-notes` | the edit adds lines the pane never reads and changes no item line |
| `open-items-filing` | a new item matches a config `checks.open-items-filing.patterns` regex (a brain-only filing call); no patterns, no check |
| `open-items-duplicate` | two open items share one number; it names the lowest free number |

No `brain.config.json`, or no `paths.waitingList`: the Waiting on you list is empty and the checks are off. The Agents list works with no config.

## How it works

It is a function-hooks plugin. `hooks/register.tsx` chains the agents module and `hooks/open-items.tsx` on `session.start` and `turn.complete`; `agent.spawn` adds and updates agent rows; `ui.render` draws the pane, the band above the prompt and the Agent row bars. It uses the shared `brain-config.ts`, `combine.ts` and `fires.ts` (`hooks/shared.list`).

## Running the tests

`claude plugin test core/mods/agents-pane`
