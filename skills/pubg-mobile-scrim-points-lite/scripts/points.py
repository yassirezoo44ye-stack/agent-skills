"""Scrim / tournament points table for PUBG Mobile-style battle royale matches.
Input CSV columns: match,team,placement,kills   (one row per team per match)
Default scoring: placement 1=10, 2=6, 3=5, 4=4, 5=3, 6=2, 7=1, 8=1, 9+=0, and 1 point per kill.
Ties: total points, then wins (WWCD), then placement points, then kills, then best placement in the latest match.
Usage: python points.py results.csv [--out standings] [--title "Scrim Day 1"] [--placement "10,6,5,4,3,2,1,1"] [--kill-points 1]
Writes standings.csv and standings.html (the HTML is a ready-to-screenshot table, Arabic and English team names work)."""
import argparse, csv, html, os, sys
from collections import defaultdict

p = argparse.ArgumentParser()
p.add_argument('csv'); p.add_argument('--out', default='standings'); p.add_argument('--title', default='Standings')
p.add_argument('--placement', default='10,6,5,4,3,2,1,1'); p.add_argument('--kill-points', type=float, default=1)
a = p.parse_args()
table = [float(x) for x in a.placement.split(',')]
def ppts(place): return table[place - 1] if 1 <= place <= len(table) else 0

rows, errors = [], []
with open(a.csv, encoding='utf-8-sig', newline='') as f:
    r = csv.DictReader(f)
    need = {'match', 'team', 'placement', 'kills'}
    cols = {c.strip().lower() for c in (r.fieldnames or [])}
    if not need <= cols: sys.exit(f'CSV needs columns {sorted(need)}; found {sorted(cols)}')
    for i, row in enumerate(r, 2):
        row = {k.strip().lower(): (v or '').strip() for k, v in row.items() if k}
        try:
            rows.append((row['match'], row['team'], int(row['placement']), int(row['kills'])))
        except ValueError:
            errors.append(f'line {i}: placement and kills must be whole numbers')
if errors: sys.exit('\n'.join(errors))

# sanity checks per match
by_match = defaultdict(list)
for m, t, pl, k in rows: by_match[m].append((t, pl))
warnings = []
for m, lst in by_match.items():
    places = [pl for _, pl in lst]
    dup = sorted({x for x in places if places.count(x) > 1})
    if dup: warnings.append(f'match {m}: placement {dup} given to more than one team')
    teams = [t for t, _ in lst]
    dupt = sorted({x for x in teams if teams.count(x) > 1})
    if dupt: warnings.append(f'match {m}: team listed twice: {dupt}')
    if 1 not in places: warnings.append(f'match {m}: no team has placement 1')

order = list(dict.fromkeys(m for m, *_ in rows))
S = defaultdict(lambda: {'pp': 0.0, 'kp': 0.0, 'kills': 0, 'wins': 0, 'played': 0, 'last': 99})
for m, t, pl, k in rows:
    s = S[t]; s['pp'] += ppts(pl); s['kp'] += k * a.kill_points; s['kills'] += k; s['played'] += 1
    if pl == 1: s['wins'] += 1
    if m == order[-1]: s['last'] = pl
res = sorted(S.items(), key=lambda kv: (-(kv[1]['pp'] + kv[1]['kp']), -kv[1]['wins'], -kv[1]['pp'], -kv[1]['kills'], kv[1]['last']))
fmt = lambda x: str(int(x)) if x == int(x) else f'{x:.1f}'
with open(a.out + '.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['rank', 'team', 'matches', 'wins', 'placement_pts', 'kills', 'total'])
    for i, (t, s) in enumerate(res, 1): w.writerow([i, t, s['played'], s['wins'], fmt(s['pp']), s['kills'], fmt(s['pp'] + s['kp'])])
trs = ''.join(f"<tr{' class=top' if i <= 3 else ''}><td>{i}</td><td class=t><bdi>{html.escape(t)}</bdi></td><td>{s['wins']}</td><td>{fmt(s['pp'])}</td><td>{s['kills']}</td><td class=tot>{fmt(s['pp'] + s['kp'])}</td></tr>" for i, (t, s) in enumerate(res, 1))
page = f"""<!DOCTYPE html><html dir="ltr"><head><meta charset="utf-8"><title>{html.escape(a.title)}</title>
<style>body{{margin:0;background:#0f1115;color:#f2f2f2;font:16px system-ui,"Segoe UI",Tahoma,sans-serif;display:flex;justify-content:center;padding:32px}}
.card{{width:min(760px,100%);background:#171a21;border-radius:16px;padding:24px}}h1{{margin:0 0 4px;font-size:30px}}p{{margin:0 0 18px;color:#9aa3b2}}
table{{width:100%;border-collapse:collapse}}th{{color:#f5b301;font-size:13px;text-align:center;padding:8px;border-bottom:2px solid #f5b301}}
td{{text-align:center;padding:10px 8px;border-bottom:1px solid #262b35}}td.t{{text-align:left;font-weight:600}}td.t bdi{{unicode-bidi:isolate}}
td.tot{{font-weight:800;color:#f5b301;font-size:18px}}tr.top td:first-child{{color:#0f1115;background:#f5b301;font-weight:800}}</style></head>
<body><div class="card"><h1 dir="auto">{html.escape(a.title)}</h1><p>{len(order)} matches · placement + {fmt(a.kill_points)} per kill</p>
<table><tr><th>#</th><th style="text-align:left">Team</th><th>WWCD</th><th>Place pts</th><th>Kills</th><th>Total</th></tr>{trs}</table></div></body></html>"""
open(a.out + '.html', 'w', encoding='utf-8').write(page)
print(f'{len(S)} teams, {len(order)} matches -> {a.out}.csv, {a.out}.html')
for w in warnings: print('CHECK:', w)
for i, (t, s) in enumerate(res[:5], 1): print(f"{i}. {t}  {fmt(s['pp'] + s['kp'])} pts ({s['wins']} WWCD, {s['kills']} kills)")
