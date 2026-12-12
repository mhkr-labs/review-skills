---
name: edit-review
description: QC a final video edit before it goes to the client. Use when someone pastes a Frame.io link (f.io or next.frame.io) or a video file and asks to review, check or QC the edit, check the maths, or run the edit checklist. Checks every number, calculation, graph and piece of on-screen text against the editor and reviewer checklists, and lists what a person still has to watch. It does not replace the human edit review.
---

# Edit review

A quality check on a finished edit. The job is to catch the basic mistakes a tired reviewer misses: wrong maths, numbers that don't match what is said, graphs out of scale, typos, text covering content, stock footage, missed notes. It runs after a person has reviewed the edit, never instead of it.

The checklist is `checklists.md` in this skill's folder. Read it before you start. The helper scripts are in `scripts/` in the same folder (the skill's base directory, shown when this skill loaded; in Claude Code it is also `${CLAUDE_PLUGIN_ROOT}/skills/edit-review/scripts`).

Speak plainly. The person running this is an editor or reviewer, not a developer. Ask at most one thing at a time, and only what you need.

## Step 1. Get the video

Ask for the Frame link if you were not given one. Then take the first route that works, without asking which:

1. **A video file is already here** (attached, or a path on the computer): use it.
2. **The Frame.io connector is connected** (you have tools such as `search_assets`, `read_assets`, `read_shares`, `read_comments`; call `mandatory_init` first if it exists):
   - Find the file. For a share link, use `read_context` to list projects, then `read_shares` (list, then assets) to find the share whose link matches; otherwise `search_assets` with the video's title.
   - `read_assets` with `get_file` gives the file's details and its media links. If you can run commands, download the smallest link that is at least 720p with `curl -L -o edit.mp4 "<link>"`. Never save or paste the link anywhere else: it is signed and expires.
   - `read_comments` on the same file gives the last round's notes. Keep them for checklist section F.
   - Use the connector read-only. Never delete, move, upload, share or change anything in Frame. Only write a comment if the person asks you to, and show them the text first.
3. **No connector**: tell the person they can connect it once (see `connect-frame.md`, two minutes), or, quicker for today: open the Frame link, click Download (the 720p option is enough), and attach the file or give its location.

If you **cannot run commands here** (a plain chat with no code tool), you cannot open a video file. Say so in one line and offer the two ways that work: run this in the Claude desktop app (Cowork) or Claude Code, where it can process the video; or, if they only want the maths checked now, send screenshots of every graphic with a number or chart plus the script, and check those.

## Step 2. Get the script

Ask for the script the video was edited from (the starred script on the card), as a link or pasted text. If they don't have it, carry on with the transcript alone and say the script was not checked. If they have the brief or the review notes, take those too.

## Step 3. Turn the video into something you can read

Run both, the transcript in the background if you can, since it is slower:

```
python3 <scripts>/extract_frames.py edit.mp4 review_out
python3 <scripts>/transcribe.py edit.mp4 review_out
```

- `review_out/sheets/` holds contact sheets, 12 frames each, with the time stamped on every frame. `review_out/frames/` holds each frame at full width; open one when a sheet is too small to read a number or word. `review_out/index.txt` maps sheets to times and lists warnings (black frames, frozen stretches).
- `review_out/transcript.txt` is what is said, with times. If transcription fails, carry on with the script and say the spoken words were not checked against the screen.

Tell the person it is running and roughly how long (a minute for frames; a few minutes for the transcript).

## Step 4. Review

Read every contact sheet, start to finish. For each frame with a number, chart, name or on-screen text, open the full frame and read it exactly.

Work through `checklists.md` section by section. For maths (section A), always write the sum out: what is shown, the calculation, the right answer. Redo calculations that came from the script too: the script can be wrong. Compare each on-screen figure to what is said within a few seconds of it in the transcript.

Lines tagged [Person] are never marked as passed. They always go in the "still needs a person" list.

Be exact and fair. Flag only what you can point to at a time in the video. When unsure, put it under "worth a look" and say why, rather than calling it a mistake.

## Step 5. Report

Use this shape, in plain words, times as M:SS:

**Verdict**: one line. "N things to fix before this goes to the client" or "No mistakes found in what Claude can check."

**Fix before it goes out**: one line each: the time, what is wrong, what it should be, and the checklist line. Example: "4:12. Graph shows £1.2M after 10 years at 7% on £500k; that's £983k (500,000 × 1.07^10). A1."

**Worth a look**: things that might be wrong, with the reason.

**Still needs a person** (always included): sound and sync, freezes and glitches, music and sound effects, colour match, the intro feel, and watching the whole video. Add any timestamps from the warnings in `index.txt`.

**What was checked**: one line: how many frames and minutes, whether the script and transcript were used, whether the Frame comments were checked.

Then offer, in one line, to put the "fix" items as comments on the video in Frame (only if the connector is connected), or to copy them as a list for Slack.
