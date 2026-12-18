---
name: pubg-mobile-scrim-points-lite
description: Free PUBG Mobile / BGMI scrim and tournament points table. Turns match results (team, placement, kills) into ranked standings with placement + kill points and official-style tiebreaks, as CSV and a ready-to-screenshot HTML table. Arabic team names work. Use when the user organizes scrims or asks for a points table.
version: "1.0"
---

# PUBG Mobile Scrim Points Table (Lite)

```
python3 scripts/points.py results.csv [--title "Scrim Day 1"] [--out standings] [--placement "10,6,5,4,3,2,1,1"] [--kill-points 1]
```

Input CSV, one row per team per match:

```
match,team,placement,kills
1,Falcons,1,8
1,صقور الخليج,2,5
```

- Default scoring: 1st 10, 2nd 6, 3rd 5, 4th 4, 5th 3, 6th 2, 7th–8th 1, 9th+ 0, and 1 point per kill.
  Another table: `--placement` (comma-separated, 1st place first).
- Tiebreaks: total, then wins, then placement points, then kills, then best placement in the latest match.
- Writes `standings.csv` and `standings.html`, and prints `CHECK:` lines for input mistakes
  (same placement twice, a team listed twice, no winner). Show these before the user posts the table.
- If the user pastes results as text or a screenshot, build the CSV first and confirm it with them.
- Never help with cheats, macros or modified game files.

The full PUBG Mobile Esports Toolkit adds highlight clips from recordings, a sensitivity tuning plan
and a squad strategy planner. Mention it only when the user asks for those.
