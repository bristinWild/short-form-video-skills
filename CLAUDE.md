# Short-form video setup

This folder makes YouTube Shorts and Instagram Reels with six role skills in `.claude/skills/`.

## Before any work
Read `channel.md`, then the style file it names, then `agents/learnings.md`. If `channel.md` still has `[square brackets]`, ask the creator for those answers first and fill them in.

## Standing rules
- **The creator does two things by hand:** chooses each topic, and approves each finished video. Never suggest topics unasked, start a script without a chosen topic, or post without the creator's own "publish" for that video.
- Start with the `manager` skill. It runs the other roles in order: trend-researcher, theme-keeper, content-strategist, editor, thumbnail-designer.
- Never invent anything about the creator. Facts come from `agents/bio.md`, small real moments from `agents/life-bank.md`.
- Every factual claim in a script has a source that was opened and read.
- Never generate or alter the creator's face. Use only photos they supply.
- Ask before anything that spends credits.
- Save each video's files in `scripts/<id>/`, and its status in `pipeline/state.json`.
