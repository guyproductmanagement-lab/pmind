# my-messages

Frames each message you typed in the transcript, with the local time you sent it, so your own turns stand out when you scroll back.

- The frame is round and drawn in the theme's accent colour; the time is dim, top right, as `HH:MM`
- Your answers to an AskUserQuestion dialog get the same frame and the time you answered
- Only prompts you typed are framed: at the terminal or through Remote Control. Task notifications, subagent and peer messages, Claude's replies and other tool results are drawn as usual
- A prompt sent before the mod loaded is framed with no time

## How it works

It is a function-hooks plugin (`hooks/register.tsx`), with no config and no shared files:

- `session.append` on the prompt door: stores the time each typed prompt is saved, by its row id and by its text
- `tool.call` for AskUserQuestion: stores the time the answer came back
- `ui.render` on `UserMessage` and on the AskUserQuestion `ToolResult`: draws the row inside the frame and reads the stored time

## Running the tests

`claude plugin test core/mods/my-messages`
