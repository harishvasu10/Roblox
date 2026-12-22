#!/usr/bin/env python3
"""Turn a script + its finished voice file into word-by-word captions.

  python tools/align_words.py --script script.txt --cast cast.json --audio voice.mp3 --out captions.json

script.txt  the exact words spoken, one line per sentence or beat.
cast.json   {"names": ["Rex", "Bubble Boy"], "speakers": ["host", "hero", ...], "colors": {"host": "red"}}
            names    = words that keep their capital letter at the start of a sentence
            speakers = who says each "quoted part" of the script, in order
            colors   = speaker -> colour name in styles/gneef.json (default: the speaker's own name)

Words are matched to the sound with a speech model (wav2vec2, forced alignment), not guessed
from the text length. Needs: ffmpeg, and `pip install torch torchaudio num2words`.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STYLE = json.loads((HERE.parent / "styles" / "gneef.json").read_text(encoding="utf-8"))
SR = 16000


def read_words(script: str, cast: dict):
    """Script text -> list of {text, say, speaker, line}."""
    script = script.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'").replace("\u2018", "'")
    script = re.sub(r"\s*[\u2014\u2013]\s*", " - ", script)
    names = {n for name in cast.get("names", []) for n in name.split()}
    speakers = list(cast.get("speakers", []))
    words, quoted, quote_no, new_sentence = [], False, -1, True
    maybe_names = set()
    for line_no, line in enumerate(l for l in script.splitlines() if l.strip()):
        new_sentence = True
        for raw in line.split():
            if raw.startswith('"'):
                quoted, new_sentence = True, True
                quote_no += 1
            speaker = None
            if quoted:
                if quote_no >= len(speakers):
                    sys.exit(f"cast.json: no speaker for quote {quote_no + 1}: {line!r}")
                speaker = speakers[quote_no]
            text = re.sub(r"[^\w?'\-%$&]", "", raw).strip("-")
            if text:
                bare = re.sub(r"('s|\?)+$", "", text)
                if new_sentence and bare not in names and not re.match(r"I('|$)", bare):
                    text = text[0].lower() + text[1:]
                elif not new_sentence and bare[:1].isupper() and bare not in names and bare != "I" and not bare.startswith("I'"):
                    maybe_names.add(bare)
                words.append({"text": text, "speaker": speaker, "line": line_no})
                new_sentence = False
            if re.search(r'[.!?]"?$', raw):
                new_sentence = True
            if raw.rstrip(".,!?").endswith('"') or re.search(r'"[.,!?]*$', raw):
                quoted = False
    if quote_no + 1 != len(speakers):
        sys.exit(f"cast.json lists {len(speakers)} speakers but the script has {quote_no + 1} quotes")
    if maybe_names:
        print("Capitalised mid-sentence, kept as written there (add to names if they are names):", ", ".join(sorted(maybe_names)))
    return words


def spoken_letters(text: str) -> str:
    """Letters the voice says for a word, in the model's alphabet (A-Z and ')."""
    def number(m):
        from num2words import num2words
        return " " + num2words(int(m.group())) + " "
    text = re.sub(r"\d+", number, text).replace("%", " percent").replace("&", " and ").replace("$", " dollars ")
    return re.sub(r"[^A-Z']", "", text.upper())


def load_audio(path: str, slow: float, semitones: float):
    """Undo our speed-up and pitch-up so the speech model hears a normal voice."""
    import torch
    af = []
    if slow != 1 or semitones:
        af = ["-af", f"rubberband=tempo={1 / slow}:pitch={2 ** (-semitones / 12)}"]
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, stdout=subprocess.PIPE).stdout
    return torch.frombuffer(bytearray(pcm), dtype=torch.float32)


def emissions(wave, bundle):
    """Letter probabilities per 20 ms, in 20 s windows with 2 s of context either side."""
    import torch
    model = bundle.get_model().eval()
    hop, win, ctx = 320, 20 * SR, 2 * SR
    parts = []
    with torch.inference_mode():
        for a in range(0, len(wave), win):
            lo, hi = max(0, a - ctx), min(len(wave), a + win + ctx)
            chunk = wave[lo:hi]
            chunk = (chunk - chunk.mean()) / (chunk.std() + 1e-7) if bundle._normalize_waveform else chunk
            em, _ = model(chunk[None])
            em = torch.log_softmax(em[0], -1)
            start = (a - lo) // hop
            parts.append(em[start:start + (min(a + win, len(wave)) - a) // hop])
    return torch.cat(parts), hop / SR


def align(words, audio, slow, semitones):
    import torch, torchaudio
    from torchaudio.functional import forced_align, merge_tokens
    bundle = torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H
    ids = {c: i for i, c in enumerate(bundle.get_labels())}
    wave = load_audio(audio, slow, semitones)
    em, step = emissions(wave, bundle)
    targets, owner = [], []
    for i, w in enumerate(words):
        letters = spoken_letters(w["text"])
        if not letters:
            sys.exit(f"Nothing to say in word {w['text']!r}")
        targets += [ids[c] for c in letters] + [ids["|"]]
        owner += [i] * len(letters) + [None]
    targets, owner = targets[:-1], owner[:-1]
    path, scores = forced_align(em[None], torch.tensor([targets]), blank=0)
    spans = merge_tokens(path[0], scores[0].exp(), blank=0)
    assert len(spans) == len(targets)
    for i, w in enumerate(words):
        mine = [s for s, o in zip(spans, owner) if o == i]
        w["start"] = mine[0].start * step / slow
        w["end"] = mine[-1].end * step / slow
        w["score"] = sum(s.score * len(s) for s in mine) / sum(len(s) for s in mine)
    return len(wave) / SR / slow


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", required=True)
    ap.add_argument("--cast", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--speed", type=float, default=1.35, help="how much the voice was sped up (our locked voice: 1.35)")
    ap.add_argument("--semitones", type=float, default=3, help="how much the voice was pitched up (our locked voice: 3)")
    a = ap.parse_args()

    cast = json.loads(Path(a.cast).read_text(encoding="utf-8"))
    words = read_words(Path(a.script).read_text(encoding="utf-8"), cast)
    colour_of = {None: "narrator", **{s: cast.get("colors", {}).get(s, s) for s in set(cast.get("speakers", []))}}
    unknown = {c for c in colour_of.values() if c not in STYLE["colors"]}
    if unknown:
        sys.exit(f"Unknown colours {unknown}; use one of {list(STYLE['colors'])}")
    length = align(words, a.audio, a.speed, a.semitones)

    out = []
    for i, w in enumerate(words):
        start = 0.0 if i == 0 else w["start"]
        end = words[i + 1]["start"] if i + 1 < len(words) else length  # each word stays until the next one
        out.append({"text": w["text"], "start": round(start, 3), "end": round(end, 3),
                    "speaker": w["speaker"] or "narrator", "color": STYLE["colors"][colour_of[w["speaker"]]],
                    "line": w["line"], "score": round(w["score"], 2)})
    Path(a.out).write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n]\n", encoding="utf-8")
    durs = sorted(o["end"] - o["start"] for o in out)
    print(f"{len(out)} words, {length:.2f} s, median {durs[len(durs) // 2]:.2f} s per word")
    for o in out:
        if o["score"] < 0.35 or o["end"] - o["start"] < 0.06 or o["end"] - o["start"] > 1.2:
            print(f"  CHECK {o['start']:7.2f}-{o['end']:.2f}  {o['text']}  (match {o['score']})")


if __name__ == "__main__":
    main()
