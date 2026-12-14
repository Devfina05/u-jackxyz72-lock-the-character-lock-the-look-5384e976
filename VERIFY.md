# Verify

- `python3 -P -s main.py --verify` → PASS: 991 chars (gate 1–1000).
- Two runs to separate `MAKEFUN_OUTPUT_DIR` directories produced byte-identical `entry.txt` (`cmp` clean), sha256 `7a40f5dbd84c3ebe2d69b6fa9e78e74740db4234487a0a6fc6174c5d521d7cec`.
- Formula covers: identity anchors + reference sheet, shot prompt template with negative prompt, seed/ref/LoRA continuity and transitions, voice profile/dialogue timing/lip-sync/ambience/music/SFX, QC (inpaint, deflicker, interpolation, upscale, export), and a FIX troubleshooting line.
