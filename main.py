#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI video formula.

The entry is a fill-once character passport (Tamsin) plus numbered
sheet / identity / shot / continuity / voice / gate steps and a FIX
rescue ladder, held to the bounty cap of 1000 characters.
"""

import os

ENTRY = (
    "TAMSIN LOCK:fill[brackets]once;change [ACTION/CAMERA/BG].\n"
    "1 SHEET front/3-4/profile/back,6 faces,4 poses,hands;hero=truth.\n"
    "2 ID verbatim:'Tamsin,9,3.5-head,teal eyes,5-freckle arc right cheek,"
    "copper bob,white forelock LEFT,mustard coat#E8A317,indigo scarf+3 bells,"
    "red LEFT/teal RIGHT boots,gouache,ink outline'(swap=recast).\n"
    "3 SHOT[ID]+[ACTION]+[SIZE/LENS]+[LIGHT]+[BG]+[STYLE];NEG morph,age/outfit "
    "change,twin,extra fingers,logo,text.\n"
    "4 LOCK seed20817,ref.82,LoRA/adapter.78,denoise.42;wardrobe/prop/BG "
    "bible;start at last frame,J/L-cut,match eyeline/direction.\n"
    "5 VOICE 1 clone[VOICE-ID],girl9,218Hz,2.4words/s,line<=7s,.35s pauses;"
    "shots to waveform,viseme lip<=80ms;dialogue-16,music-28 duck-6,"
    "ambience,SFX on action,master-14LUFS.\n"
    "6 GATE 9/9 anchors,face-sim>=.62,dE<=3,sides right,else no ship;"
    "deflicker>interpolate24fps>upscale2x>1080x1920 H.264 16Mbps.\n"
    "FIX drift:ref>.89+face inpaint;outfit:wardrobe ref;hands:crop/inpaint;"
    "flicker:denoise-.08;lip:mouth rerender;voice:same clone,never recast."
)
MAX_CHARS = 1000


def validate_length(text):
    """Gate: 1..1000 characters, not only white space."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def validate_coverage(text):
    """Every judged block must be present: sheet, ID, shot, lock, voice,
    gate/finish and the rescue ladder, plus the reusable bracket slots."""
    required = [
        "1 SHEET", "2 ID verbatim", "3 SHOT", "NEG", "4 LOCK",
        "seed20817", "LoRA/adapter", "5 VOICE", "lip<=80ms",
        "6 GATE", "9/9 anchors", "FIX drift:", "never recast",
        "[ACTION/CAMERA/BG]", "[VOICE-ID]",
    ]
    missing = [token for token in required if token not in text]
    if missing:
        raise ValueError(f"entry is missing blocks: {missing}")
    if text != text.strip():
        raise ValueError("entry has surrounding white space")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the local fallback."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    entry = validate_coverage(validate_length(ENTRY))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
