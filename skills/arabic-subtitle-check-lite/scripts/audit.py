"""Audit an SRT/VTT file: overlaps, gaps, too short/long cues, reading speed and line length.
Arabic-aware: diacritics, tatweel and direction marks are not counted.
Usage: python audit.py subs.srt [--max-chars 42] [--max-lines 2] [--max-cps 17] [--min-ms 833] [--max-ms 7000] [--min-gap 80]"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import srtlib

p = argparse.ArgumentParser()
p.add_argument('file'); p.add_argument('--max-chars', type=int, default=42)
p.add_argument('--max-lines', type=int, default=2); p.add_argument('--max-cps', type=float, default=17)
p.add_argument('--min-ms', type=int, default=833); p.add_argument('--max-ms', type=int, default=7000)
p.add_argument('--min-gap', type=int, default=80); p.add_argument('--json', action='store_true')
a = p.parse_args()
cues = srtlib.read(a.file)
issues = []
def add(c, kind, detail): issues.append({'cue': c['n'], 'time': srtlib.fmt(c['start']), 'issue': kind, 'detail': detail})
for i, c in enumerate(cues):
    dur = c['end'] - c['start']
    text = ' '.join(c['lines'])
    if dur <= 0: add(c, 'bad_timing', 'end is not after start')
    elif dur < a.min_ms: add(c, 'too_short', f'{dur} ms')
    elif dur > a.max_ms: add(c, 'too_long', f'{dur} ms')
    if len(c['lines']) > a.max_lines: add(c, 'too_many_lines', f"{len(c['lines'])} lines")
    for l in c['lines']:
        n = srtlib.visible_len(l)
        if n > a.max_chars: add(c, 'line_too_long', f'{n} chars: {l}')
    if dur > 0:
        cps = srtlib.visible_len(text.replace(' ', '')) / (dur / 1000)
        if cps > a.max_cps: add(c, 'reading_speed', f'{cps:.1f} chars/sec')
    if not text.strip(): add(c, 'empty', 'no text')
    if i + 1 < len(cues):
        gap = cues[i + 1]['start'] - c['end']
        if gap < 0: add(c, 'overlap', f'overlaps next cue by {-gap} ms')
        elif gap < a.min_gap: add(c, 'tight_gap', f'{gap} ms before next cue')
if a.json:
    print(json.dumps({'cues': len(cues), 'issues': issues}, ensure_ascii=False, indent=2))
else:
    print(f'{len(cues)} cues, {len(issues)} issues')
    for x in issues: print(f"#{x['cue']} {x['time']}  {x['issue']}: {x['detail']}")
sys.exit(1 if issues else 0)
