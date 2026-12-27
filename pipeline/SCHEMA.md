# Script package format

One JSON file per video, `scripts/<id>/<id>.json`. It holds everything a renderer needs: what is said, what is shown, and when. There is no renderer in this repo, so treat this as the specification for one. Without a renderer, the same file works as a precise shot list for editing by hand.

Check a package with `python3 pipeline/validate.py scripts/<id>/<id>.json`. If you change a name or limit here, change `validate.py` too.

## Top level

| Field | Required | Rules |
|---|---|---|
| `id` | yes | Lowercase letters, numbers, `-` and `_`, up to 64 characters. Same as the file name |
| `title` | yes | 1 to 100 characters |
| `language` | no | Two-letter code, default `en` |
| `video_mode` | no | `collage` or `motion` (default) |
| `script` | yes | 1 to 20 beats, in order |
| `voice_notes` | yes | See below |
| `colours` | no | `background` (end card), `text` (captions), `accent` (word being spoken), each `#RRGGBB` |
| `palette` | collage only | Optional. `paper`, `ink`, `caption`, `accent1`, `accent2`, `accent3`, each `#RRGGBB` |
| `cover` | collage: yes | `expression`, and `text` of up to 5 words and 30 characters |

Unknown fields are errors.

## Beat (`script[]`)

| Field | Required | Rules |
|---|---|---|
| `narration` | yes | 1 to 600 characters. Spoken, and captioned word for word. Holds the audio tags |
| `on_screen_text` | yes | Up to 80 characters |
| `visual` | collage: yes | What the beat shows |

**Audio tags** such as `[excited]` go in `narration` only, 3 to 5 in the whole video. The renderer must leave them out of captions and titles.

## `voice_notes`

| Field | Rules |
|---|---|
| `tone` | Up to 120 characters |
| `pace` | Required: `slow`, `medium` or `fast`. Eleven v4 ignores it |
| `emphasis` | Optional list, up to 20 items of 60 characters |

## Visuals in collage mode
Every visual is `"type": "face"`.

`on` is **one word from that beat's narration**: the thing happens when that word is first spoken.

| Field | Required | Rules |
|---|---|---|
| `expression` | yes | A face name |
| `expression_swap` | no | `{ "to": face, "on": word }` |
| `figure` | no | `body` (default), `floating_head`, or `none` (once per video at most) |
| `pose` | no | A pose name, default `stand` |
| `position` | no | `left`, `centre` (default), `right` |
| `background` | yes | A background name |
| `props` | no | Up to 4 of `{ "name", "side", "on" }`. `side`: `left`, `right`, `top`, `held` |
| `big_text` | no | `{ "text", "on" }`, text up to 12 characters |
| `elements` | no | Up to 6 cards, kinds below |
| `sfx` | no | `{ "name", "on" }`. At most 4 in the whole video, each name once |
| `transition` | no | How the beat comes in, default `cut` |

### Names
- **Faces:** `neutral`, `deadpan`, `smile`, `excited`, `side_eye`, `whisper`, `wink`, `thinking`, `confused`, `sad`, `sunglasses`, `cyber`
- **Poses:** `stand`, `point`, `sit_laptop`, `sit_desk`, `shrug`, `wave`, `arms_crossed`, `walk`
- **Paper backgrounds:** `matchbox`, `notebook`, `graph`, `desk`, `street`, `sky`, `rain`, `stripes`, `night`, `noticeboard`
- **Real places:** `workspace`, `living_room`, `bedroom`, `kitchen`, `cafe`, `city_street`, `commute`, `rooftop`, `server_room`
- **Props:** `phone`, `laptop`, `cup`, `spray_can`, `lock`, `key`, `warning_sign`, `robot`, `brain`, `magnifier`, `money`, `clock`, `calendar`, `envelope`, `camera`, `eye`, `chip`, `chain`, `trophy`, `car`, `follow_button`
- **Sounds:** `paper_rustle`, `stamp`, `click`, `ding`, `pop`, `whoosh`, `pour`, `keyboard`, `thud`
- **Transitions:** `cut`, `page_flip`, `slide`, `zoom_through`, `slide_left`, `slide_right`, `slide_up`, `slide_down`

Don't use a `held` prop with `whisper` or `thinking`: those faces use an arm.

## Visuals in motion mode

| `type` | Required | Optional | Shows |
|---|---|---|---|
| `title` | | `headline`, `sub`, `elements` | Big headline card |
| `item` | `number` (1 to 20) | `title`, `elements` | Numbered item with a badge |
| `demo` | `elements` | `url` (up to 40), `title` | Browser window |

`headline`, `sub` and `title` are up to 80 characters.

## Elements (both modes)

| `kind` | Fields and limits |
|---|---|
| `heading`, `bullet`, `check`, `cross`, `strike`, `highlight` | `text` up to 80 |
| `text` | `text` up to 140 |
| `chip` | `text` up to 30 |
| `stat` | `value` up to 8, optional `label` up to 80 |
| `bars` | `values`: 2 to 6 numbers, optional `labels` up to 12 each |
| `compare` | `before` and `after`, up to 60 each |

## What a renderer should produce
In `out/<id>/`: `final.mp4` (1080x1920), `cover.jpg`, `captions.srt`, and `meta.json` with the voice and model really used. The sound levels are in the Sound section of `styles/face-collage.md`.
