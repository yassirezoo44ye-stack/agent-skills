"""Minimal SRT/VTT reader and writer shared by all tools. Standard library only."""
import re

TIME = re.compile(r'(\d{1,2}):(\d{2}):(\d{2})[,.](\d{3})')
ARABIC = re.compile(r'[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]')
DIACRITICS = re.compile(r'[ً-ٰٟۖ-ۭـ]')
MARKS = re.compile(r'[‎‏‪-‮⁦-⁩]')


def to_ms(t):
    h, m, s, ms = map(int, TIME.match(t.strip()).groups())
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def fmt(ms):
    ms = max(0, int(round(ms)))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def read(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read().replace('\r\n', '\n').replace('\r', '\n')
    cues = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.split('\n')
        idx = next((i for i, l in enumerate(lines) if '-->' in l), None)
        if idx is None:
            continue
        a, b = lines[idx].split('-->')
        try:
            start, end = to_ms(a), to_ms(b.split()[0])
        except (AttributeError, IndexError):
            continue
        cues.append({'n': len(cues) + 1, 'start': start, 'end': end,
                     'lines': [l for l in lines[idx + 1:] if l.strip()]})
    return cues


def write(path, cues):
    with open(path, 'w', encoding='utf-8') as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{fmt(c['start'])} --> {fmt(c['end'])}\n" + '\n'.join(c['lines']) + '\n\n')


def visible_len(s):
    """Characters a viewer sees: no diacritics, tatweel or direction marks."""
    return len(MARKS.sub('', DIACRITICS.sub('', s)))


def is_arabic(s):
    return bool(ARABIC.search(s))
