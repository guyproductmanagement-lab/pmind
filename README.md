# pmind

A second brain for product managers, run by Claude Code. Give it your calls, docs and chat threads. It remembers every fact with a link to where it came from, and helps you do the job from there. Nothing goes out without your yes, and your files stay on your machine ([details](brain/docs/privacy.md)).

What it does for you:

- **Writes from what you know.** PRDs, decisions, decks, posts and meeting prep, drafted from your own notes
- **Tears into your work first.** Stress-tests a PRD, deck, release notes or data readout the way a tough reader would
- **Watches competitors.** One file each, and what they ship that you don't
- **Runs the rest of the job.** Roadmap, metrics, customer interviews and prototypes
- **Doesn't make things up.** Every claim links to its source; with no source it says "not in the sources" instead of guessing
- **Learns from you.** Gets better with each correction you make
- **Comes with helpers.** Agents for research, audits, fixes, reading code and pulling data, plus optional [session add-ons](brain/docs/mods.md)

## See how data moves through it

[![pmind data flow map: inputs, intake, stores, transforms, checks and outputs, with one path lit](https://guyproductmanagement-lab.github.io/pmind/flow-v10.png)](https://guyproductmanagement-lab.github.io/pmind/)

[Open the interactive map](https://guyproductmanagement-lab.github.io/pmind/). Click any box to light its path, from the inputs that feed it to the outputs it reaches.

## Try it (about 5 minutes)

Needs Claude Code and git, with your git name and email set (`git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`, once per machine).

```bash
git clone https://github.com/guyproductmanagement-lab/pmind my-brain
cd my-brain
bash brain/core/scripts/deploy.sh
claude
```

On Windows in PowerShell, run the deploy line as `& "$env:ProgramFiles\Git\bin\bash.exe" brain/core/scripts/deploy.sh`: `bash` is not on the PowerShell path. In Git Bash the lines above work as they are.

Install takes under a minute. Then type `/start`: about 25 short questions, one at a time, about 4 minutes; skip any you like. After that, paste a call or a doc and say "ingest this".

Or tell Claude Code: "install pmind from https://github.com/guyproductmanagement-lab/pmind using its brain/docs/install.md".

In Claude Cowork or the Claude desktop app, use the same brain as a plugin: [pmind-plugin](https://github.com/guyproductmanagement-lab/pmind-plugin).

## More

[Every command](brain/docs/commands.md) · [How it works](brain/docs/how-it-works.md) · [Data and privacy](brain/docs/privacy.md) · [Connect your tools](brain/connectors/README.md) · [Upgrade](brain/docs/install.md#upgrade) · [Uninstall](brain/docs/install.md#uninstall)

MIT license ([LICENSE](LICENSE)), except `brain/core/mods/next-steps/`, a fork of next-steps by Thariq Shihipar ([its license](brain/core/mods/next-steps/LICENSE)). Contributing: [CONTRIBUTING.md](brain/docs/CONTRIBUTING.md).
