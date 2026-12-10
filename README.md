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

[![pmind data flow map: inputs, intake, stores, transforms, checks and outputs, with one path lit](https://guyproductmanagement-lab.github.io/pmind/flow-dark.png)](https://guyproductmanagement-lab.github.io/pmind/)

[Open the interactive map](https://guyproductmanagement-lab.github.io/pmind/). Click any box to light its path, from the inputs that feed it to the outputs it reaches.

## Try it (1 minute)

Needs Claude Code and git.

```bash
git clone https://github.com/guyproductmanagement-lab/pmind my-brain
cd my-brain && bash brain/core/scripts/deploy.sh
claude
```

Type `/start` when you want it to learn your company and you.

Or tell Claude Code: "install pmind from https://github.com/guyproductmanagement-lab/pmind using its brain/docs/install.md".

In Claude Cowork or the Claude desktop app, use the same brain as a plugin: [pmind-plugin](https://github.com/guyproductmanagement-lab/pmind-plugin).

## More

[Every command](brain/docs/commands.md) · [How it works](brain/docs/how-it-works.md) · [Data and privacy](brain/docs/privacy.md) · [Connect your tools](brain/connectors/README.md) · [Upgrade](brain/docs/install.md#upgrade) · [Uninstall](brain/docs/install.md#uninstall)

MIT license ([LICENSE](LICENSE)), except `brain/core/mods/next-steps/`, a fork of next-steps by Thariq Shihipar ([its license](brain/core/mods/next-steps/LICENSE)). Contributing: [CONTRIBUTING.md](brain/docs/CONTRIBUTING.md).
