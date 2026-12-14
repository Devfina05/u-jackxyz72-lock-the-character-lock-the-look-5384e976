#!/usr/bin/env python3
"""Write the locked-character AI video formula to entry.txt."""
import os
import sys

ENTRY = """NIA (original): 9, round face, copper bob+teal bow, freckles, mustard overalls, red scarf, 4-head body.
1 REF: front/¾/side/back, 6 expressions, hands; lock hex palette/outfit/props; paste identity verbatim in prompts, never redesign.
2 SHOT=[Nia+anchors]+[action/emotion]+[place/props]+[lens/angle/move]+[light]+[flat storybook style]; NEG: extra fingers, changed hair/outfit/face, text, morph.
3 CONTINUITY: seed 4217 always; ref/LoRA/adapter strength .8; prior-last+next-first frames as refs; log wardrobe/prop/bg/shot; cut on action, match pose/eyeline.
4 VOICE: one profile (bright child,150wpm,fixed pitch/energy); record lines first ≤12 words, animate to waveform, lip-sync plosives/pauses; room tone/ambience, music −18dB ducked, SFX on visible action.
5 QC: diff vs sheet; masked regen/inpaint drift/hands, deflicker, interpolate 12→24fps, 2× upscale last; 1080p H.264, −14LUFS.
FIX drift↑ref/LoRA↓motion; outfit:repeat anchors/NEG; lips:shorten,frontal CU; flicker:lock seed/light."""


def main() -> int:
    if "--verify" in sys.argv[1:]:
        ok = 1 <= len(ENTRY) <= 1000 and bool(ENTRY.strip())
        print(f"{'PASS' if ok else 'FAIL'}: {len(ENTRY)} chars (gate 1-1000)")
        return 0 if ok else 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
