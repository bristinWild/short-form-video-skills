# Runbook: from topic to posted video

The creator does two things by hand: chooses the topic, and approves the finished video. The skills do the rest.

Each video has an id, `<date>-<short-name>`, and a folder, `scripts/<id>/`. Its status is in `pipeline/state.json`: `scripting`, `script_ready`, `rendering`, `delivered`, `published`, or `do_not_publish` with a reason.

## 0. Topic ideas (only when the creator asks)
1. Run trend-researcher, theme-keeper, then content-strategist. Skip anything in `agents/learnings.md`, or already turned down (`_rejected_topics` in `state.json`).
2. Offer 3 or 4 topics, best first. For each: a one-line angle, why now with a source link, its theme bucket, and the hook. Read every source before offering it.
3. Wait. If the creator turns some down, add them to `_rejected_topics`.

## A. Topic to script
1. Check `state.json` so the topic isn't already in progress. Read `channel.md`, the style file, `agents/learnings.md`, `agents/life-bank.md` and `agents/bio.md`.
2. Run the roles in order. If the facts don't hold up, tell the creator and offer a better angle. Don't swap the topic.
3. Write the script in the dopamine loop: 45 to 55 seconds, 125 to 150 words, 14 to 18 beats.
4. Use a real life moment, or a fact from the bio, or leave it out. Never invent one.
5. Save `scripts/<id>/<id>.json` and `scripts/<id>/post-kit.md` (titles, YouTube description, Instagram caption, hashtags, sources).
6. Run `python3 pipeline/validate.py scripts/<id>/<id>.json` and fix every error.
7. Show the creator the script, and add a row to `agents/learnings.md`.

## B. Script to video
**With a renderer:** send it the package, then check what comes back.

**Without one:** give the creator, in this order:
1. The narration as one block, tags included, to paste into the voice tool.
2. A shot list: one row per beat, with the time, picture, on-screen text, sound and transition.
3. The cover text and expression.

They put it together in an editor such as CapCut or DaVinci Resolve.

**Check before showing it as finished:** the right voice, voice clearly louder than effects, no tag read aloud or shown, nothing cut off, facts match the sources. Then send the video, cover and post kit, and wait for "publish".

## C. Publish
Only when the creator says "publish" and it's clear which video.

1. Check `state.json` and the scheduling tool, so nothing is posted twice.
2. Post to YouTube as a Short and to Instagram as a Reel, with the text from the post kit.
3. Pick the cover frame. Some scheduling tools can't take a separate cover picture, only a frame of the video, so the style guide asks for one early frame that works as a cover.
4. Apply the AI label choice from `channel.md`.
5. Check that both posts are live. Instagram can take a few minutes: wait, and don't post again. If one platform fails, retry only that one.
6. Save the links and time in `state.json`.

## D. Learn
At 48 hours and 7 days, log the numbers and the watch chart in `agents/learnings.md`. Change one rule at a time, with the date.
