# scripts_lab: script agents

Three Claude Code agents for our Shorts' stories. Order: **idea-agent → Harish picks → script-writer → clip-timer**. The channel-analyst feeds the first two.

| Agent | File | Use it for |
|---|---|---|
| idea-agent | `.claude/agents/idea-agent.md` | Start of every Short: 3 tested, ranked ideas, then an IDEA CARD for the script-writer. |
| channel-analyst | `.claude/agents/channel-analyst.md` | Study any YouTube channel: top Shorts, their words, and a blueprint (hook, middle hook, storyline, payoff). |
| script-writer | `.claude/agents/script-writer.md` | Pitch 4 stories, write the full script with shot notes, rewrite from notes, grade a draft. |

Rulebooks they read:
- `BASEPLATE_IDEA_BOOK.md`: the 31 Baseplate story Shorts above 10M views, idea shapes and recipes (2026-12-27).
- `SCRIPT_PLAYBOOK.md`: story engines, beat sheet, line rules, scorecard, do-not-use list, output format.
- `COMPETITOR_BLUEPRINTS.md`: blueprints of Baseplate, Blocko, Gneef, SensBlox, Volze from 22 top Shorts (2026-12-21).

How to use in a Claude Code session on this repo: ask "use the idea-agent for the next Short" or "use the channel-analyst agent on @somechannel".
In claude.ai chats, the same rules are saved as the skill `roblox-horror-script-writer`.

## Clip timing agent

| Agent | File | Use it for |
|---|---|---|
| clip-timer | `.claude/agents/clip-timer.md` | How many seconds each clip lasts and the word it changes on (Baseplate's timing), plus a check of finished videos. |

Files in `clip_timing/`: `BASEPLATE_CLIP_RULES.md` (the findings from 1,609 cuts), `plan_clips.mjs` (planner), `check_cuts.py` (video check).
Example: "use the clip-timer agent on the Short #7 script".
