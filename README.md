# pmind

A second brain for product managers, run by Claude Code. Give it your calls, docs and chat threads. It remembers every fact with a link to where it came from, and helps you do the job from there. Nothing goes out without your yes, and your files stay on your machine ([details](docs/privacy.md)).

What it does for you:

- **Writes from what you know.** PRDs, decisions, decks, posts and meeting prep, drafted from your own notes
- **Tears into your work first.** Stress-tests a PRD, deck or release notes the way a tough reader would
- **Watches competitors.** One file each, and what they ship that you don't
- **Runs the rest of the job.** Roadmap, metrics, customer interviews and prototypes
- **Doesn't make things up.** Every claim links to its source; with no source it says "not in the sources" instead of guessing
- **Learns from you.** Gets better with each correction you make
- **Comes with helpers.** Agents for research, audits, fixes, reading code and pulling data, plus optional [session add-ons](docs/mods.md)

## Try it (1 minute)

Needs Claude Code, git and Python 3.9+. Python runs the session start and the source check on every save.

```bash
git clone https://github.com/guyproductmanagement-lab/pmind my-brain
cd my-brain
claude
```

Paste a customer call and say "ingest this". Type `/start` when you want it to learn your company and you. To keep your brain private and still get updates, follow the [install guide](docs/install.md).

## More

[Every command](docs/commands.md) · [How it works](docs/how-it-works.md) · [Data and privacy](docs/privacy.md) · [Connect your tools](connectors/README.md) · [Upgrade](docs/install.md#upgrade) · [Uninstall](docs/install.md#uninstall)

MIT license ([LICENSE](LICENSE)), except `core/mods/next-steps/`, a fork of next-steps by Thariq Shihipar ([its license](core/mods/next-steps/LICENSE)). Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).
