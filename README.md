# Review Skills: AI QC for final edits

Checks a final edit for basic mistakes: the maths, every number and graph against what's said, spelling and on-screen text, text covering content, stock footage, and the last round's notes. It runs after your own review. It does not replace it.

## Quickest way: any AI (ChatGPT, Claude, Gemini)

1. Open [EDIT-REVIEW-PROMPT.md](EDIT-REVIEW-PROMPT.md), click the copy button (top right of the file), and paste it into a new chat.
2. It tells you exactly what to send: the video (or screenshots of the graphics) and the script.
3. You get a list of fixes with timestamps, and what you still need to check yourself.

## Best way on Claude: install it once

Claude can then open Frame links and go through the whole video by itself.

**Claude desktop app or claude.ai**
1. Open Customize, then Plugins, then Add, then Add marketplace.
2. Paste `mhkr-labs/review-skills` and add it.
3. Find **Review Skills** in the list and click Add.

Updates arrive on their own when the checklists change.

**Claude Code**
- Same Claude account as above? It's already there.
- Otherwise run:
  `claude plugin marketplace add mhkr-labs/review-skills`
  `claude plugin install review-skills@review-skills`

## Connect Frame (once, optional, 2 minutes)

This lets Claude open Frame links and read the comments itself.

1. In Claude: Customize, then Connectors. Connect **Frame.io** (or click +, Add custom connector, name `Frame.io`, URL `https://mcp.frame.io/v1/mcp`).
2. Sign in with the team Frame login and click Allow.
3. Set Read-only tools to Always allow.

In Claude Code: run `/mcp`, pick frame-io, Authenticate.

Skip this if you like: just download the video from Frame (720p is enough) and give Claude the file.

## Use it

Best in the **Claude desktop app (Cowork)** or **Claude Code**, because Claude needs to run a small tool to look through the video.

Type `/review-skills:edit-review` or just say "review this edit" and paste:
- the Frame link (or the downloaded video), and
- the script it was edited from (the starred script on the card).

It takes a few minutes. You get: fixes with timestamps, things worth a look, and what you still need to check yourself.

In a plain claude.ai chat it can't open a video, so it will ask for screenshots of the graphics plus the script and check the maths from those.
