# House style: motion graphics

A style with no camera and no photos of you, so it's the quicker one to start with. To use it, name this file in `channel.md`.

The dopamine loop, opening and follow rules, tone, audio tags and sound rules in `styles/face-collage.md` apply here too. This file wins on footage, look and pace. Packages use `"video_mode": "motion"`.

## Footage
- Clean motion graphics, real screen recordings of the tools, code typing in a terminal, and simple 3D or UI cards.
- No camera footage, and almost no AI video. Higgsfield is only for the odd shot that none of the elements below can show.

## Look
- Warm off-white background.
- Every demo sits inside a rounded browser window with a soft shadow.
- A progress pill at the top shows the current item, like "3/7".
- Each item has a big number badge in its own colour.

## Pace
- A visual change every 1.2 to 1.8 seconds.
- Elements pop in fast. Demos get a slow push-in.

## Sound
- At most 4 soft effects in the whole video, none repeated, and no automatic sounds. The voice is always clearly loudest: levels are in the Sound section of `styles/face-collage.md`.
- No background music.
- 3 to 5 audio tags in every script, by the rules in `styles/face-collage.md`.
- End on the brand end card, with no separate subscribe scene.

## Hook
- Point back to Part 1 and its views only when a real Part 1 exists, using its real view count on the day.
- Otherwise use the hook from the format brief.

## Voice and captions
- The narrator set in `channel.md`: energetic, near 165 words per minute (about 2.75 words per second).
- Captions follow the Captions section in the editor skill.

## Script format
Write the script as numbered items. Split each item into beats of 1.2 to 1.8 seconds, and name the on-screen element for every beat:

| Element | Use it for | Say in the script |
|---|---|---|
| Number badge | Opening each item | Number, colour, item name |
| Browser-window recording | Showing a tool working | The site or app, and the exact clicks to record |
| Terminal typing | Commands, code, prompts | The exact text typed |
| UI card (flat or simple 3D) | A fact, number, warning or comparison | The exact words on the card |
| Higgsfield shot (rare) | Something no other element can show | The 9:16 prompt, and why it's needed |

Example layout (placeholder content, not a real script):

| Time | Pill | Voice | On screen | Motion and sound |
|---|---|---|---|---|
| 0:04.0 | 1/5 | "Number one, [tool]." | Number badge: 1, orange, [tool] | Pop in, pop |
| 0:05.5 | 1/5 | "Just paste your prompt..." | Browser-window recording: [tool], paste prompt, click Generate | Slow push-in, click |
| 0:07.0 | 1/5 | "...and the app is ready." | UI card: "App ready" | Pop in, whoosh |

## Check before hand-over
- Every beat names one element, and no beat runs past 1.8 seconds without a visual change.
- The pill total matches the number of items.
- The word count fits the target length at about 2.75 words per second.
- Recordings show the real tool, never a mocked-up result.
- Any Higgsfield shot has a reason next to it.
