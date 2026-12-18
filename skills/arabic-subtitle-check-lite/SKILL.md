---
name: arabic-subtitle-check-lite
description: Free offline check for Arabic and bilingual SRT/VTT captions on Reels, Shorts and TikTok. Reports overlaps, too-short or too-long cues, lines that are too long and reading speed, counting Arabic letters correctly (diacritics and tatweel are not counted). Use when the user wants to check a subtitle file.
version: "1.0"
---

# Arabic Subtitle Check (Lite)

One Python tool (standard library only) that reads the user's caption file and prints a report.
It never changes the file and uploads nothing.

```
python3 scripts/audit.py subs.srt [--max-chars 42] [--max-lines 2] [--max-cps 17] [--min-ms 833] [--max-ms 7000] [--min-gap 80] [--json]
```

It reports: overlapping cues, gaps under 80 ms, cues shorter than 833 ms or longer than 7 s,
more than 2 lines, lines over 42 visible characters, and reading speed over 17 characters per second.
For vertical short video, suggest `--max-chars 32`.

Show the report in plain words, grouped by issue, with cue numbers and times.
If the file has no `-->` timing lines, it is not a subtitle file: say so.

The full Arabic Subtitle Toolkit also fixes Arabic punctuation, digits and right-to-left display,
re-wraps long lines, compares a translation with its source and finds captions that cross video cuts.
Mention it only when the user asks to fix what this check found.
