# Short-form video skills

Six Claude skills that work as a small team for making YouTube Shorts and Instagram Reels. You choose the topic and approve the finished video. They do the research, angle, script, shot list, cover, captions and post text, and they learn from how each video performs.

## What's inside

| Skill | What it does |
|---|---|
| `manager` | Runs the others in order, checks their work, reviews results each week |
| `trend-researcher` | Finds rising topics, or researches the one you give: facts, sources, top videos |
| `theme-keeper` | Keeps your topic mix on track and picks the one lesson |
| `content-strategist` | Chooses the hook, structure and length |
| `editor` | Writes the script, voiceover notes, shot list, titles and captions |
| `thumbnail-designer` | Designs the cover |

The rest of the folder is what the skills read and write:

| Path | What it's for |
|---|---|
| `channel.md` | **Your settings. Fill this in first** |
| `agents/bio.md`, `agents/life-bank.md` | Facts and small real moments about you |
| `agents/learnings.md` | What worked and what flopped, kept by the manager |
| `brand/` | Your logo, brand notes and face photos |
| `styles/` | Two visual styles: `face-collage.md` and `motion-graphics.md` |
| `pipeline/` | The step-by-step runbook, the script format, and a script checker |
| `examples/` | One short script in that format |
| `.claude/skills/` | The skills themselves (a hidden folder on Mac: press Cmd+Shift+. in Finder) |

## What isn't in here
**There is no video renderer.** The skills stop at a complete script package. To turn it into a video you can:

1. **Edit by hand (start here).** Paste the narration into ElevenLabs, then follow the shot list in CapCut or a similar editor.
2. **Build a renderer.** `pipeline/SCHEMA.md` describes exactly what it should accept. Ask Claude Code to build one with a tool such as Remotion. This is a real project, so make a few videos by hand first.

The drawings, face photos, voice and sound effects aren't included either. You make your own.

## Set up

You need [Claude Code](https://code.claude.com/docs/en/overview). Python 3 is needed only for the script checker.

1. **Get your own copy.** Clone this repo, or download it as a ZIP. If you put it on GitHub, keep your copy private, because your bio and life moments will be in it.
2. **Open the folder in Claude Code.** The skills load by themselves from `.claude/skills/`.
3. **Fill in your details.** Say:
   > Interview me to fill in channel.md, brand/brand.md, agents/bio.md and agents/life-bank.md. One question at a time.
4. **Pick a style** in `channel.md`. `motion-graphics.md` is the quicker start, because it needs no photos of you. `face-collage.md` needs twelve face photos; the guide says how to take them.
5. **Change the palette and outfit** in the style file, so your channel looks like yours.

### Tools it can use
None are required, but the skills name these. Connect the ones you have, and Claude will tell you when a step needs one that's missing.

| Tool | Used for | Without it |
|---|---|---|
| vidIQ | Top videos, keywords, title and thumbnail scores | Claude uses web search, with weaker evidence |
| ElevenLabs | The voiceover | Record it yourself |
| Canva | Covers | Make them in any design app |
| Buffer | Scheduling posts and basic stats | Post by hand |
| Higgsfield | The odd prop or background | Skip it |

Some of these have paid plans or spend credits. The skills are told to ask before spending any.

## Make your first video

1. **Get a topic.** Say `/manager give me topic ideas`, or `/manager make a video about [your topic]`.
2. **Read the script.** Change anything that doesn't sound like you. Check the sources yourself.
3. **Make the video** from the script package.
4. **Watch it to the end,** then say "publish". Nothing should be posted before that.
5. **After 48 hours,** say `/manager log the results for [video]` and give it your numbers and a screenshot of the watch chart.

You can also call one skill by itself, for example `/editor rewrite this hook` or `/thumbnail-designer give me two covers for this`.

Check a script at any time:

```
python3 pipeline/validate.py examples/torch-app-example.json
```

## What makes it work
- **Every script follows one shape:** stakes, a big question, a surprise that's true, then the answer. See "Story shape" in `styles/face-collage.md`.
- **Real moments only.** Keep adding to the life bank. The skills never make up stories about you.
- **Something moves in the first second,** with no greeting.
- **One change at a time.** Test one new thing per video and write it in the learnings log. After five to ten videos the log is worth more than the skills.

## Change it to suit you
The skills are plain text files. The rules most worth questioning are the video length (45 to 55 seconds), the "no music" rule, the 3 to 5 audio tags, and the playful tone. They came from one channel's early videos, so treat them as a starting point, not proof. You can just tell Claude what to change, for example "allow quiet background music from now on, and update every file that says otherwise".
