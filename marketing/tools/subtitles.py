"""Build and check Mybizz burned-in subtitle files (.ass).

Subtitles are burned into every finished film and Short with FFmpeg (marketing/film-production/
film-production-reference.md, process P11). This tool writes the subtitle file; FFmpeg burns it in.

How the file is made
  1. The text is the script, word for word: the intro, the narration of every scene and the outro
     (marketing/scripts/<video>-<title>[-<lang>].md; the outro text is the shared clip SC-N in
     shared-clip-scripts.md). For a Short, --text-file gives the text instead.
  2. Whisper (faster-whisper, model "base", already on the PC) listens to the file that the subtitles
     will be burned into, and records when each word is spoken. The words are cached next to the video.
  3. The script words are matched to the spoken words. Each script word takes the time of the word it
     matches; words that did not match take their time from the gap between matched words.
  4. Each sentence becomes one subtitle, split at a comma or at the middle when it is too long for the
     frame, and broken into balanced lines. The style is the one Mybizz style (config section 7).

`burn` then runs one FFmpeg pass that burns the subtitles in and overlays the Mybizz contact lockup
(brand-assets/mybizz-lockup-contact.png, made by make_lockup.py), so the picture is re-encoded once.

One method for every language and every format. --format sets the picture shape: film (1920 x 1080),
portrait (1080 x 1920, for Shorts) or square (1080 x 1080). --partial is for a Short: only the script
words that Whisper finds in the Short's own sound are kept.

Run from WSL with video_explainer's Python, which holds Whisper:
  cd /mnt/c/data-mybizz-mgt/marketing/tools && ~/video_explainer/.venv/bin/python subtitles.py build fda-1 --lang de
  cd /mnt/c/data-mybizz-mgt/marketing/tools && ~/video_explainer/.venv/bin/python subtitles.py check fda-1 --lang de
"""
import argparse
import difflib
import glob
import json
import math
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
MARKETING = os.path.dirname(HERE)
SCRIPTS = os.path.join(MARKETING, "scripts")
SHARED = os.path.join(SCRIPTS, "shared-clip-scripts.md")
WIP = os.path.join(MARKETING, "brand-assets", "wip-videos")
LANGS = ("en", "fr", "de", "es", "it")

# The Mybizz subtitle style (film-production-config.md, section 7).
FONT = "Roboto"
PRIMARY = "&H00FFFFFF"   # white text
BOX = "&H00BD0002"       # Professional Blue #0200BD box, fully opaque (ASS writes colours as blue, green, red)
CHAR_WIDTH = 0.55        # average character width as a share of the font size (a safe, wide value)
FORMATS = {
    "film":     dict(w=1920, h=1080, size=60,  margin_v=60,  margin_lr=80, lines=2),
    "portrait": dict(w=1080, h=1920, size=72,  margin_v=420, margin_lr=60, lines=3),
    "square":   dict(w=1080, h=1080, size=60,  margin_v=80,  margin_lr=60, lines=3),
}
DONE = os.path.join(MARKETING, "brand-assets", "done-videos")
LOCKUP = os.path.join(MARKETING, "brand-assets", "mybizz-lockup-contact.png")
# Where the contact lockup goes (film-production-config.md, section 8). Times are seconds from the start;
# a negative start counts back from the end of the video.
LOCKUP_PLACE = {
    "film":     dict(w=450, x="W-w-40",   y="40",  windows=[(0, 4), (-6, None)]),
    "portrait": dict(w=760, x="(W-w)/2",  y="260", windows=[(-3, None)]),
    "square":   dict(w=400, x="W-w-40",   y="40",  windows=[(-3, None)]),
}
HOLD = 0.15              # seconds a subtitle stays after its last word
MIN_SHOW = 0.4           # shortest time a subtitle stays on screen
ABBR = {"z.", "b.", "bzw.", "ca.", "usw.", "etc.", "nr.", "dr.", "hr.", "fr.", "st.", "mr.", "mrs.",
        "ms.", "vs.", "inkl.", "ggf.", "d.", "h.", "u.", "a.", "o.", "p.m.", "a.m."}


# ---------------------------------------------------------------- script text

def script_path(video, lang):
    found = []
    for p in glob.glob(os.path.join(SCRIPTS, video + "-*.md")):
        stem = os.path.basename(p)[:-3]
        suffix = stem.rsplit("-", 1)[-1]
        if lang == "en" and suffix not in LANGS:
            found.append(p)
        elif lang != "en" and suffix == lang:
            found.append(p)
    if len(found) != 1:
        sys.exit("Expected one script for %s (%s) in %s, found %d" % (video, lang, SCRIPTS, len(found)))
    return found[0]


def shared_clip(lang, clip):
    """The script text of a shared clip (for example SC-1) in one language."""
    col, cur = None, None
    for line in open(SHARED, encoding="utf-8").read().splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.search(r"Script \((\w\w)\)", line)
        if m:
            cur = m.group(1).lower()
            col = next(i for i, c in enumerate(cells) if c.startswith("Script ("))
        elif cells[0] == clip and cur == lang:
            return cells[col]
    sys.exit("No text for %s in %s" % (clip, lang))


def clean(text):
    return text.replace("*", "").strip()


def script_paragraphs(video, lang):
    path = script_path(video, lang)
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"^## (.*)$", text, flags=re.M)
    sections = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    paragraphs = []
    for name, body in sections:
        if name.startswith("Intro"):
            lines = [clean(l) for l in body.splitlines() if l.strip()]
            paragraphs.append(" ".join(lines))
        elif name == "Narration":
            scenes = re.split(r"^\*\*Scene (\d+) — .*?\*\*\s*$", body, flags=re.M)
            for i in range(2, len(scenes), 2):
                for l in scenes[i].splitlines():
                    l = l.strip()
                    if l and not l.startswith("*On screen"):
                        paragraphs.append(clean(l))
        elif name.startswith("Outro"):
            m = re.search(r"SC-\d", body)
            if m:
                paragraphs.append(shared_clip(lang, m.group(0)))
    return path, paragraphs


def text_file_paragraphs(path):
    return [clean(l) for l in open(path, encoding="utf-8").read().splitlines() if l.strip()]


# ---------------------------------------------------------------- words and tokens

def chunks(word):
    """Lowercase letter and digit pieces of a word, without accents: 'KI-Empfang' gives ki, empfang."""
    s = unicodedata.normalize("NFKD", word)
    s = "".join(c for c in s if not unicodedata.combining(c)).casefold()
    return re.findall(r"[^\W_]+", s)


def split_sentences(par):
    frags = re.split(r"(?<=[.!?…])\s+", par.strip())
    out = []
    for f in frags:
        if out:
            last = out[-1].split()[-1]
            if last.lower() in ABBR or re.fullmatch(r"[A-Za-zÀ-ÿ]\.", last):
                out[-1] += " " + f
                continue
        out.append(f)
    return [s for s in out if s]


def build_words(paragraphs):
    words = []  # each: dict(text, sent, toks)
    sent = 0
    for par in paragraphs:
        for s in split_sentences(par):
            for w in s.split():
                words.append({"text": w, "sent": sent, "toks": chunks(w)})
            sent += 1
    return words


# ---------------------------------------------------------------- Whisper

def listen(media, lang, use_cache=True, cache_dir=WIP):
    cache = os.path.join(cache_dir, os.path.splitext(os.path.basename(media))[0] + ".words.json")
    if use_cache and os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(media):
        print("Whisper words read from", cache)
        return json.load(open(cache, encoding="utf-8"))
    from faster_whisper import WhisperModel
    print("Whisper is listening to", media, "(this takes a few minutes)")
    model = WhisperModel("base", device="cpu", compute_type="int8", local_files_only=True)
    segments, info = model.transcribe(media, language=lang, word_timestamps=True, beam_size=5)
    words = []
    for seg in segments:
        for w in seg.words or []:
            words.append({"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
    data = {"language": lang, "duration": round(info.duration, 3), "words": words}
    with open(cache, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print("Whisper heard %d words; saved to %s" % (len(words), cache))
    return data


# ---------------------------------------------------------------- alignment

def align(words, heard, partial):
    """Give every script word a (start, end) time, or None when the word is outside a partial file."""
    S = [(c, i) for i, w in enumerate(words) for c in w["toks"]]
    W = [(c, i) for i, w in enumerate(heard["words"]) for c in chunks(w["w"])]
    dur = heard["duration"]
    times = [None] * len(S)
    wt = lambda k: (heard["words"][W[k][1]]["start"], heard["words"][W[k][1]]["end"])
    sm = difflib.SequenceMatcher(None, [c for c, _ in S], [c for c, _ in W], autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size >= (3 if partial else 2)]
    matched = 0
    for b in blocks:
        for k in range(b.size):
            times[b.a + k] = wt(b.b + k)
        matched += b.size

    def spread(a0, a1, t0, t1):
        n = a1 - a0
        if n <= 0:
            return
        if t1 - t0 < 0.05 * n:
            t1 = t0 + 0.05 * n
        weights = [len(S[k][0]) for k in range(a0, a1)]
        total, t = float(sum(weights)), t0
        for k, wgt in zip(range(a0, a1), weights):
            d = (t1 - t0) * wgt / total
            times[k] = (t, t + d)
            t += d

    if blocks:
        first, last = blocks[0], blocks[-1]
        after_a, after_b = last.a + last.size, last.b + last.size
        if not partial:
            spread(0, first.a, 0.0, wt(first.b)[0])
            spread(after_a, len(S), wt(after_b - 1)[1], dur)
        else:
            # Whisper heard words before or after the matched stretch: the script words right beside
            # the stretch, as many as were heard, take that time. The rest are outside the Short.
            m = min(first.a, first.b)
            spread(first.a - m, first.a, 0.0, wt(first.b)[0])
            m = min(len(S) - after_a, len(W) - after_b)
            spread(after_a, after_a + m, wt(after_b - 1)[1], dur)
        for p, q in zip(blocks, blocks[1:]):
            spread(p.a + p.size, q.a, wt(p.b + p.size - 1)[1], wt(q.b)[0])
    word_times = [None] * len(words)
    index = {}
    for k, (c, wi) in enumerate(S):
        if times[k] is not None:
            index.setdefault(wi, []).append(times[k])
    for wi, ts in index.items():
        word_times[wi] = (min(t[0] for t in ts), max(t[1] for t in ts))
    # A word with no letters or digits (for example a dash) follows the word before it, inside the kept range.
    kept = [i for i, t in enumerate(word_times) if t is not None]
    if kept:
        for i, w in enumerate(words):
            if not w["toks"] and kept[0] < i < kept[-1]:
                prev = max(j for j in kept if j < i)
                word_times[i] = (word_times[prev][1], word_times[prev][1])
    return word_times, matched, len(S)


# ---------------------------------------------------------------- blocks and lines

def cpl(fmt):
    f = FORMATS[fmt]
    return max(10, int((f["w"] - 2 * f["margin_lr"]) / (f["size"] * CHAR_WIDTH)))


def split_block(ws, maxchars):
    text = " ".join(w["text"] for w in ws)
    if len(text) <= maxchars or len(ws) < 2:
        return [ws]
    best, best_gap = None, None
    run = 0
    lens = [len(w["text"]) + 1 for w in ws]
    for i in range(len(ws) - 1):
        run += lens[i]
        if re.search(r"[,;:—–]$", ws[i]["text"]):
            gap = abs(run - (len(text) - run))
            if best is None or gap < best_gap:
                best, best_gap = i + 1, gap
    if best is None:
        run, best = 0, 1
        for i in range(len(ws) - 1):
            run += lens[i]
            best = i + 1
            if run >= len(text) / 2:
                break
    return split_block(ws[:best], maxchars) + split_block(ws[best:], maxchars)


def wrap(texts, width, max_lines):
    total = sum(len(t) for t in texts) + len(texts) - 1
    k = max(1, min(max_lines, math.ceil(total / width)))
    target = math.ceil(total / k)
    while True:
        lines, cur = [], ""
        for t in texts:
            if cur and len(cur) + 1 + len(t) > target:
                lines.append(cur)
                cur = t
            else:
                cur = (cur + " " + t) if cur else t
        lines.append(cur)
        if len(lines) <= k or target >= width:
            return lines
        target += 1


def make_blocks(words, word_times, fmt):
    f = FORMATS[fmt]
    width = cpl(fmt)
    maxchars = f["lines"] * width
    sentences = {}
    for i, w in enumerate(words):
        if word_times[i] is not None:
            sentences.setdefault(w["sent"], []).append(dict(w, t=word_times[i]))
    blocks = []
    for s in sorted(sentences):
        for ws in split_block(sentences[s], maxchars):
            timed = [w["t"] for w in ws if w["toks"]]
            if not timed:
                continue
            lines = wrap([w["text"] for w in ws], width, f["lines"])
            blocks.append([min(t[0] for t in timed), max(t[1] for t in timed), lines])
    blocks.sort(key=lambda b: b[0])
    return blocks


def finish_times(blocks, duration):
    for i, b in enumerate(blocks):
        end = max(b[1] + HOLD, b[0] + MIN_SHOW)
        if i + 1 < len(blocks):
            end = min(end, blocks[i + 1][0] - 0.02)
        end = min(end, duration)
        b[1] = max(end, b[0] + 0.05)
    return blocks


# ---------------------------------------------------------------- the .ass file

def stamp(t):
    cs = int(round(t * 100))
    return "%d:%02d:%02d.%02d" % (cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100)


def ass_text(blocks, fmt):
    f = FORMATS[fmt]
    head = [
        "[Script Info]",
        "; Mybizz subtitles, written by subtitles.py",
        "ScriptType: v4.00+",
        "PlayResX: %d" % f["w"],
        "PlayResY: %d" % f["h"],
        "WrapStyle: 2",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Mybizz,%s,%d,%s,%s,%s,%s,0,0,0,0,100,100,0,0,3,6,0,2,%d,%d,%d,1"
        % (FONT, f["size"], PRIMARY, PRIMARY, BOX, BOX, f["margin_lr"], f["margin_lr"], f["margin_v"]),
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for s, e, lines in blocks:
        text = "\\N".join(l.replace("{", "(").replace("}", ")") for l in lines)
        head.append("Dialogue: 0,%s,%s,Mybizz,,0,0,0,,%s" % (stamp(s), stamp(e), text))
    return "\n".join(head) + "\n"


def base_name(name, lang, fmt):
    """File name stem: <name>-<lang>, or <name>-square-<lang> for the square copy of a Short."""
    return "%s%s-%s" % (name, "-square" if fmt == "square" else "", lang)


def out_path(name, lang, fmt):
    return os.path.join(WIP, base_name(name, lang, fmt) + ".ass")


# ---------------------------------------------------------------- commands

def get_paragraphs(args):
    if args.text_file:
        return args.text_file, text_file_paragraphs(args.text_file)
    return script_path(args.video, args.lang), script_paragraphs(args.video, args.lang)[1]


def build(args):
    fmt = args.format
    media = args.media or os.path.join(WIP, base_name(args.name or args.video, args.lang, fmt) + "-unsubtitled.mp4")
    if not os.path.exists(media):
        sys.exit("Media file not found: " + media)
    src, paragraphs = get_paragraphs(args)
    words = build_words(paragraphs)
    heard = listen(media, args.lang, not args.no_cache, args.cache_dir or WIP)
    word_times, matched, total = align(words, heard, args.partial)
    blocks = finish_times(make_blocks(words, word_times, fmt), heard["duration"])
    target = args.out or out_path(args.name or args.video, args.lang, fmt)
    if os.path.exists(target) and not args.force:
        sys.exit("Exists, not overwritten (use --force): " + target)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(ass_text(blocks, fmt))
    kept = sum(1 for t in word_times if t is not None)
    pct = 100.0 * matched / max(1, total)
    print("Script: %s" % src)
    print("Subtitles: %d, for %d of %d script words" % (len(blocks), kept, len(words)))
    print("Matched to spoken words: %d of %d (%.0f%%)" % (matched, total, pct))
    if not args.partial and pct < 90:
        print("WARNING: under 90%% matched. The narration in %s may differ from the script." % media)
    print("Written:", target)


def esc(path):
    """A file path written for an FFmpeg filter."""
    return path.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def duration_of(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "default=nw=1:nk=1", path], capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def burn(args):
    fmt = args.format
    base = base_name(args.name or args.video, args.lang, fmt)
    media = args.media or os.path.join(WIP, base + "-unsubtitled.mp4")
    ass = args.ass or os.path.join(WIP, base + ".ass")
    out = args.out or os.path.join(DONE, base + ".mp4")
    for need in (media, ass) + (() if args.no_lockup else (LOCKUP,)):
        if not os.path.exists(need):
            sys.exit("File not found: " + need)
    if os.path.exists(out) and not args.force:
        sys.exit("Exists, not overwritten (use --force): " + out)
    dur = duration_of(media)
    subs = "subtitles=filename='%s'" % esc(ass)
    if args.no_lockup:
        cmd_in, graph = ["-i", media], ["-vf", "scale=in_range=auto:out_range=tv,format=yuv420p," + subs]
    else:
        pl = LOCKUP_PLACE[fmt]
        on = "+".join("between(t,%.2f,%.2f)" % (max(0, dur + a if a < 0 else a), dur if b is None else b)
                      for a, b in pl["windows"])
        graph = ["-filter_complex",
                 "[1:v]scale=%d:-1[lk];[0:v]scale=in_range=auto:out_range=tv,format=yuv420p[m];[m][lk]overlay=x=%s:y=%s:enable='%s':shortest=1[v];[v]%s[out]"
                 % (pl["w"], pl["x"], pl["y"], on, subs), "-map", "[out]", "-map", "0:a?"]
        cmd_in = ["-i", media, "-loop", "1", "-i", LOCKUP]
    cmd = (["ffmpeg", "-hide_banner", "-y" if args.force else "-n"] + cmd_in + graph +
           ["-c:v", "libx264", "-crf", "20", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", out])
    print("Burning in:", media)
    print(" ".join(cmd))
    sys.exit(subprocess.run(cmd).returncode)


def read_ass(path):
    text = open(path, encoding="utf-8").read()
    res = {k: int(v) for k, v in re.findall(r"^PlayRes([XY]): (\d+)", text, flags=re.M)}
    events = []
    for m in re.finditer(r"^Dialogue: \d+,(\d+):(\d+):(\d+)\.(\d+),(\d+):(\d+):(\d+)\.(\d+),[^,]*,[^,]*,\d+,\d+,\d+,[^,]*,(.*)$",
                         text, flags=re.M):
        g = m.groups()
        s = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 100
        e = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 100
        events.append((s, e, g[8].replace("\\N", " ")))
    return res, events


def check(args):
    fmt = args.format
    path = args.ass or out_path(args.name or args.video, args.lang, fmt)
    if not os.path.exists(path):
        sys.exit("Subtitle file not found: " + path)
    res, events = read_ass(path)
    _, paragraphs = get_paragraphs(args)
    problems = []
    f = FORMATS[fmt]
    if res.get("X") != f["w"] or res.get("Y") != f["h"]:
        problems.append("picture size %sx%s is not the %s size %dx%d" % (res.get("X"), res.get("Y"), fmt, f["w"], f["h"]))
    for i, (s, e, _) in enumerate(events):
        if e <= s:
            problems.append("subtitle %d ends before it starts" % (i + 1))
        if i and s < events[i - 1][1] - 1e-6:
            problems.append("subtitle %d overlaps the one before" % (i + 1))
        if i and s < events[i - 1][0]:
            problems.append("subtitle %d is out of order" % (i + 1))
    script = [c for w in build_words(paragraphs) for c in w["toks"]]
    shown = [c for _, _, t in events for w in t.split() for c in chunks(w)]
    if args.partial:
        n = len(shown)
        ok = any(script[i:i + n] == shown for i in range(0, len(script) - n + 1)) if n else False
        if not ok:
            problems.append("the subtitle words are not one unbroken stretch of the script")
    elif script != shown:
        sm = difflib.SequenceMatcher(None, script, shown, autojunk=False)
        diffs = [t for t in sm.get_opcodes() if t[0] != "equal"]
        problems.append("the subtitle words differ from the script (%d differences, first at script word %d)"
                        % (len(diffs), diffs[0][1] + 1 if diffs else 0))
    print("Subtitle file:", path)
    print("Subtitles: %d; script words in subtitles: %d of %d" % (len(events), len(shown), len(script)))
    if problems:
        for p in problems:
            print("FAIL:", p)
        sys.exit(1)
    print("PASS: format, order, no overlap, and text equal to the script.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("build", "check", "burn"):
        p = sub.add_parser(name)
        p.add_argument("video", help="video code, for example fda-1 (also the script name)")
        p.add_argument("--lang", required=True, choices=LANGS)
        p.add_argument("--format", default="film", choices=sorted(FORMATS))
        p.add_argument("--partial", action="store_true", help="a Short: keep only the words found in its sound")
        p.add_argument("--text-file", help="text of a Short, one paragraph a line, instead of the script")
        p.add_argument("--name", help="subtitle file name, instead of the video code (for example fda-1-short-1)")
    b = sub.choices["build"]
    b.add_argument("--media", help="the video the subtitles are burned into (default: wip-videos/<video>-<lang>-unsubtitled.mp4)")
    b.add_argument("--out", help="subtitle file path, instead of the standard name")
    b.add_argument("--no-cache", action="store_true", help="listen again instead of reading the saved words")
    b.add_argument("--cache-dir", help="folder for the saved Whisper words, instead of wip-videos")
    b.add_argument("--force", action="store_true", help="replace an existing subtitle file")
    u = sub.choices["burn"]
    u.add_argument("--media", help="the picture without subtitles (default: wip-videos/<name>-<lang>-unsubtitled.mp4)")
    u.add_argument("--ass", help="subtitle file (default: wip-videos/<name>-<lang>.ass)")
    u.add_argument("--out", help="finished file (default: done-videos/<name>-<lang>.mp4)")
    u.add_argument("--no-lockup", action="store_true", help="burn in the subtitles without the contact lockup")
    u.add_argument("--force", action="store_true", help="replace an existing finished file")
    sub.choices["check"].add_argument("--ass", help="subtitle file to check, instead of the standard name")
    args = ap.parse_args()
    {"build": build, "check": check, "burn": burn}[args.cmd](args)


if __name__ == "__main__":
    main()
