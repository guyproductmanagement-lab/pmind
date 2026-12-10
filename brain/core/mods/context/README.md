# context mod

What the model reads, never what it may do. It loads rules, primes subagents and nudges toward fan-out; denying calls is the gate's job. The brain pull, the top recurring rules and the brain's commits at session start are `core/scripts/startup.py`'s.

## What it does

- Loader: a Read, Edit, Write, MultiEdit, Grep or Glob of a path under `brainRoot` adds every rules file under `rulesRoots` whose `loads_on:` glob matches the brain-relative path (`paths:` is read too; with no `rulesRoots`, `.claude/rules/`)
    - Once per rule per agent loop: the main thread and each subagent apart
    - Again after a `/clear`, or a compaction of that loop
    - `loads_on: index` never path-loads; `archive/` folders never load
    - Acts in every session, the brain's own included; in a session at the brain root it leaves `.claude/rules/` out, since Claude Code loads that folder there itself
- Subagents: on SubagentStart, the `agentLines` file, plus each rules folder the Agent brief named (`core/rules/<folder>/`), matched by agent type and call order; the Agent input is never changed
- The owner's prompts: the fan-out note on a multi-part work ask (not on plain questions; `fanOut.limit` adds a sentence on how many agents may run at once), the correction check, the mid-task note while an agent runs (`autonomy.newIdea`, PERSONAL.md § Autonomy setting, New idea mid-session: `build` treats a new idea as a go, else save and ask), the `replyExamples` file. `checks.<id>.off: true` turns the fan-out, correction or mid-task note off
- Solo-watch: a soft note at `fanOut.threshold` main-thread calls (8) and at twice it; with `fanOut.block` set to true (default off), the second step denies that one call and its retry passes
- Session start: no pull and no lists. `core/scripts/startup.py`, the brain's SessionStart hook, pulls origin (fast-forward only) and prints the top 5 rules by their `Recurred:` dates and `git log --since=yesterday --oneline` (40 lines, `commits.skip` left out); it runs in a session at the brain root
- Gate picker, first turn-on: at session start and on each owner prompt, when `core/scripts/gates.py next --json` names an unanswered gate, a note to ask that one gate's question (`gates.py ask-text <id>`) before other work, wait for on, off or later, and run `gates.py set <id> <answer>`; one gate per prompt, nothing once all are answered, never to a subagent. gates.py comes from `PM_BRAIN_ENGINE`, then `brainRoot`, then the engine in `.pm-brain/install.json`; missing or failing, it adds nothing
- An Edit or Write refused because the file changed since the read: one note to read it again and merge

Prompt, solo and session-start notes act in a session inside the brain or started in the home folder (or anywhere with `"scope": "global"`). Every note logs one fire to the fire log (config `fires.dir`, else `<brain>/.pm-brain/mod-fires/`) naming `checks.<id>.rule`; ids: loader, agent-lines, agent-folder, fan-out, solo-watch, correction, mid-task, reply-examples, changed-under-me, gate-picker.

## Setup

```bash
claude plugin install context@pmind
```

## Config

`brainRoot`, `rulesRoots`, `rulesIndex`, `agentLines`, `replyExamples`, `fanOut`, `agentTypes`, `autonomy`, `checks`, `scope` from `brain.config.json` (see [`docs/mods.md`](../../../docs/mods.md)).

## Running the tests

```bash
claude plugin validate --strict core/mods/context
claude plugin test core/mods/context
node core/mods/context/tests/acme.mjs                       # loader cases and the folder fixture on acme (selftest row loader)
node core/mods/context/tests/disk.mjs --config <brain.config.json>   # the folder fixture on any brain
```
