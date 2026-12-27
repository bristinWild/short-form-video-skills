"""Check a script package against SCHEMA.md. Usage: python3 pipeline/validate.py scripts/<id>/<id>.json"""
import json, os, re, sys

path = sys.argv[1]
d = json.load(open(path, encoding="utf-8"))
errs = []
def need(ok, msg):
    if not ok: errs.append(msg)
def text(v, n, where, lo=1):
    need(isinstance(v, str) and lo <= len(v) <= n, f"{where}: text of {lo}-{n} chars needed")
def keys(o, allowed, where):
    for k in set(o) - set(allowed): errs.append(f"{where}: unknown field {k}")

EL = {"heading": {"text": 80}, "text": {"text": 140}, "bullet": {"text": 80}, "check": {"text": 80},
      "cross": {"text": 80}, "chip": {"text": 30}, "strike": {"text": 80}, "highlight": {"text": 80},
      "stat": {"value": 8}, "bars": {}, "compare": {"before": 60, "after": 60}}
VIS = {"title": ["headline", "sub", "elements"], "item": ["number", "title", "elements"],
       "demo": ["elements", "url", "title"]}

FACES = "neutral deadpan smile excited side_eye whisper wink thinking confused sad sunglasses cyber".split()
POSES = "stand point sit_laptop shrug wave arms_crossed walk sit_desk".split()
BACKS = ("matchbox notebook graph desk street sky rain stripes night noticeboard "
         "workspace living_room bedroom kitchen cafe city_street commute rooftop server_room").split()
PROPS = ("phone laptop cup spray_can lock key warning_sign robot brain magnifier money clock calendar "
         "envelope camera eye chip chain trophy car follow_button").split()
SFX = "paper_rustle stamp click ding pop whoosh pour keyboard thud".split()
FACE_KEYS = ["type", "expression", "expression_swap", "figure", "pose", "position", "background",
             "props", "big_text", "elements", "sfx", "transition"]

def one_of(v, names, where): need(v in names, f"{where}: {v!r} not allowed")
TAG = re.compile(r"\[[^\[\]]*\]")  # audio tags: direction for the voice, never shown or counted as words
def spoken(t): return " ".join(TAG.sub(" ", str(t)).split())
def strings(o):
    if isinstance(o, str): return [o]
    if isinstance(o, dict): o = list(o.values())
    return [s for x in o for s in strings(x)] if isinstance(o, list) else []
def words_of(t): return [w for w in (re.sub(r"[^\w]", "", x.lower()) for x in t.split()) if w]
def on(o, narration, where, required=False):
    if "on" not in o:
        need(not required, where + ": 'on' needed")
        return
    w = words_of(str(o["on"]))
    need(len(w) == 1 and w[0] in words_of(spoken(narration)), f"{where}: 'on' word {o['on']!r} not in narration")

def face(v, narration, w):
    keys(v, FACE_KEYS, w + " visual")
    one_of(v.get("expression"), FACES, w + " expression")
    one_of(v.get("background"), BACKS, w + " background")
    one_of(v.get("figure", "body"), ["body", "floating_head", "none"], w + " figure")
    one_of(v.get("pose", "stand"), POSES, w + " pose")
    one_of(v.get("position", "centre"), ["left", "centre", "right"], w + " position")
    one_of(v.get("transition", "cut"), ["cut", "page_flip", "slide", "zoom_through",
           "slide_left", "slide_right", "slide_up", "slide_down"], w + " transition")
    if "expression_swap" in v:
        x = v["expression_swap"]
        keys(x, ["to", "on"], w + " expression_swap")
        one_of(x.get("to"), FACES, w + " expression_swap.to")
        on(x, narration, w + " expression_swap", True)
    need(len(v.get("props", [])) <= 4, w + ": at most 4 props")
    for x in v.get("props", []):
        keys(x, ["name", "side", "on"], w + " prop")
        one_of(x.get("name"), PROPS, w + " prop")
        one_of(x.get("side", "left"), ["left", "right", "top", "held"], w + " prop side")
        on(x, narration, w + " prop")
    for x in v.get("sfx", []):
        keys(x, ["name", "on"], w + " sfx")
        one_of(x.get("name"), SFX, w + " sfx")
        on(x, narration, w + " sfx")
    if "big_text" in v:
        x = v["big_text"]
        keys(x, ["text", "on"], w + " big_text")
        text(x.get("text"), 12, w + " big_text")
        on(x, narration, w + " big_text")

mode = d.get("video_mode", "motion")
collage = mode == "collage"
need(re.fullmatch(r"[a-z]{2}", str(d.get("language", "en"))), "language: two-letter code such as en")
keys(d, ["id", "title", "language", "video_mode", "script", "voice_notes", "colours"] + (["palette", "cover"] if collage else []), "top")
if collage:
    cov = d.get("cover") or {}
    keys(cov, ["expression", "text"], "cover")
    one_of(cov.get("expression"), FACES, "cover expression")
    text(cov.get("text"), 30, "cover text")
    need(len(str(cov.get("text", "")).split()) <= 5, "cover text: 5 words at most")
    pal = d.get("palette", {})
    keys(pal, ["paper", "ink", "caption", "accent1", "accent2", "accent3"], "palette")
    for k, x in pal.items(): need(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(x)), f"palette.{k}")
    need(sum((b.get("visual") or {}).get("figure") == "none" for b in d.get("script") or []) <= 1,
         "figure none: at most once per video")
    used = [x.get("name") for b in d.get("script") or [] for x in (b.get("visual") or {}).get("sfx", [])]
    need(len(used) <= 4 and len(used) == len(set(used)), f"sfx: at most 4 in the video, each once (has {used})")
need(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", str(d.get("id"))), "id: bad format")
need(os.path.basename(path) == f"{d.get('id')}.json", "id must equal the file name")
text(d.get("title"), 100, "title")
need(mode in ("motion", "collage"), "video_mode: motion or collage")
raw = json.dumps(d, ensure_ascii=False)
need("[LIFE" not in raw, "unfilled [LIFE] gap")
beats = d.get("script") or []
need(1 <= len(beats) <= 20, "script: 1-20 beats")
for i, b in enumerate(beats, 1):
    w = f"beat {i}"
    keys(b, ["narration", "on_screen_text", "visual"], w)
    text(b.get("narration"), 600, w + " narration")
    need(spoken(b.get("narration", "")), w + " narration: nothing to say besides tags")
    need(not re.search(r"[\[\]]", spoken(b.get("narration", ""))), w + " narration: unmatched square bracket")
    text(b.get("on_screen_text"), 80, w + " on_screen_text")
    v = b.get("visual")
    if v is None:
        need(not collage, w + ": collage needs a face visual")
        continue
    t = v.get("type")
    if collage and t == "face": face(v, str(b.get("narration", "")), w)
    elif collage or t not in VIS: errs.append(f"{w}: visual type {t} not allowed"); continue
    if t != "face": keys(v, ["type"] + VIS[t], w + " visual")
    for k, n in (("headline", 80), ("sub", 80), ("title", 80), ("url", 40)):
        if k in v: text(v[k], n, f"{w} {k}")
    if t == "item": need(type(v.get("number")) is int and 1 <= v["number"] <= 20, w + ": number 1-20")
    els = v.get("elements", [])
    need(len(els) <= 6 and (t != "demo" or els), w + ": 1-6 elements")
    for e in els:
        k = e.get("kind")
        if k not in EL: errs.append(f"{w}: element kind {k}"); continue
        extra = {"stat": ["label"], "bars": ["values", "labels"]}.get(k, [])
        keys(e, ["kind", *EL[k], *extra], f"{w} {k}")
        for f, n in EL[k].items(): text(e.get(f), n, f"{w} {k}.{f}")
        if k == "stat" and "label" in e: text(e["label"], 80, w + " stat.label")
        if k == "bars":
            vals = e.get("values", [])
            need(2 <= len(vals) <= 6 and all(type(x) in (int, float) and x >= 0 for x in vals), w + " bars.values")
            for l in e.get("labels", []): text(l, 12, w + " bars.label")
vn = d.get("voice_notes", {})
keys(vn, ["tone", "pace", "emphasis"], "voice_notes")
need(vn.get("pace") in ("slow", "medium", "fast"), "voice_notes.pace: slow, medium or fast needed")
need(len(vn.get("tone", "")) <= 120, "voice_notes.tone")
need(len(vn.get("emphasis", [])) <= 20 and all(len(x) <= 60 for x in vn.get("emphasis", [])), "voice_notes.emphasis")
c = d.get("colours", {})
keys(c, ["background", "text", "accent"], "colours")
for k, x in c.items(): need(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(x)), f"colours.{k}")
tags = [t for b in beats for t in TAG.findall(str(b.get("narration", "")))]
need(3 <= len(tags) <= 5, f"audio tags: 3 to 5 in the narration (has {len(tags)})")
need("[laughs]" not in [t.lower() for t in tags], "audio tags: use [laughing], not [laughs]")
shown = {**d, "script": [{k: x for k, x in b.items() if k != "narration"} for b in beats]}
need(not any(TAG.search(x) for x in strings(shown)), "audio tags belong in narration only")
words = sum(len(spoken(b.get("narration", "")).split()) for b in beats)
print(f"{len(beats)} beats, {len(tags)} tags, {words} words, about {words / 2.75:.0f}s")
print("\n".join("ERROR " + e for e in errs) or "OK")
sys.exit(bool(errs))
