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

## See it

From the demo brain in [`examples/acme-notes/`](examples/README.md):

```text
You:    [pastes a customer call] ingest this
Brain:  the call saved word for word, a digest with quotes, one row in the call index
You:    [pastes a second customer with the same problem] ingest this
Brain:  "Offline edits get lost when two people edit the same note": 2 sources, promoted to an insight
You:    stress test drafts/2026-11-07-prd-offline-edits.md
Brain:  5 gaps, worst first, each with a fix
```

## Try it (5 minutes)

Needs Claude Code, git and Python 3.9+ (on Windows, `py -3` for `python3`).

```bash
git clone https://github.com/guyproductmanagement-lab/pmind my-brain && cd my-brain
git remote rename origin upstream && git branch --unset-upstream
python3 core/scripts/start.py
```

Open Claude Code in `my-brain`, paste a call and say "ingest this".

Or let Claude do it: open Claude Code in an empty folder and say "install pmind from https://github.com/guyproductmanagement-lab/pmind using its docs/install.md". The [install guide](docs/install.md) has every step.

## More

[Every command](docs/commands.md) · [How it works](docs/how-it-works.md) · [Data and privacy](docs/privacy.md) · [Connect your tools](connectors/README.md) · [Upgrade](docs/install.md#upgrade) · [Uninstall](docs/install.md#uninstall)

MIT license ([LICENSE](LICENSE)), except `core/mods/next-steps/`, a fork of next-steps by Thariq Shihipar ([its license](core/mods/next-steps/LICENSE)). Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).
