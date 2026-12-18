# Agent Skills by Yassir

Free, offline [Agent Skills](https://agentskills.io) (SKILL.md) for Claude Code, Codex, Cursor, Gemini CLI and other agents.
Built for Arabic-speaking creators and PUBG Mobile / BGMI communities.

| Skill | What it does |
| --- | --- |
| [arabic-subtitle-check-lite](skills/arabic-subtitle-check-lite) | Audits Arabic and bilingual SRT/VTT captions: overlaps, too-short cues, long lines and reading speed, counting Arabic letters correctly (diacritics and tatweel ignored). |
| [pubg-mobile-scrim-points-lite](skills/pubg-mobile-scrim-points-lite) | Turns scrim or tournament results into a ranked points table (placement + kills, official-style tiebreaks), as CSV and a ready-to-screenshot HTML table. Arabic team names work. |

## Install

```
npx skills add yassirezoo44ye-stack/agent-skills
```

Or copy a folder from `skills/` into `~/.claude/skills/` (Claude Code) or your agent's skills folder.
Both skills use Python 3.8+ standard library only and never change your original files.

## Full versions

- **Arabic Subtitle Toolkit** adds fixing Arabic punctuation, digits and right-to-left display, re-wrapping long lines, translation-vs-source checks and captions that cross video cuts: https://agensi.io/skills/arabic-subtitle-toolkit-5-offline-caption-tools
- **PUBG Mobile Esports Toolkit** adds highlight clips from match recordings, a sensitivity tuning plan and a squad strategy planner: https://agensi.io/skills/pubg-mobile-esports-toolkit-points-highlights-strategy

## Fair play

The PUBG skills only help with organizing, practice, settings and content. They refuse cheats, macros and game file changes.

## License

MIT
