# scripts_lab: script agents

Two Claude Code agents for writing our Shorts' scripts:

| Agent | File | Use it for |
|---|---|---|
| channel-analyst | `.claude/agents/channel-analyst.md` | Study any YouTube channel: top Shorts, their words, and a blueprint (hook, middle hook, storyline, payoff). |
| script-writer | `.claude/agents/script-writer.md` | Pitch 4 stories, write the full script with shot notes, rewrite from notes, grade a draft. |

Rulebooks they read:
- `SCRIPT_PLAYBOOK.md`: story engines, beat sheet, line rules, scorecard, do-not-use list, output format.
- `COMPETITOR_BLUEPRINTS.md`: blueprints of Baseplate, Blocko, Gneef, SensBlox, Volze from 22 top Shorts (2026-12-21).

How to use in a Claude Code session on this repo: ask "use the script-writer agent to pitch Short #10" or "use the channel-analyst agent on @somechannel".
In claude.ai chats, the same rules are saved as the skill `roblox-horror-script-writer`.

## Clip timing agent

| Agent | File | Use it for |
|---|---|---|
| clip-timer | `.claude/agents/clip-timer.md` | How many seconds each clip lasts and the word it changes on (Baseplate's timing), plus a check of finished videos. |

Files in `clip_timing/`: `BASEPLATE_CLIP_RULES.md` (the findings from 1,609 cuts), `plan_clips.mjs` (planner), `check_cuts.py` (video check).
Example: "use the clip-timer agent on the Short #7 script".
