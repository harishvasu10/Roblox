# camera_lab: the camera agent

| What | Where |
|---|---|
| The agent | `.claude/agents/camera-director.md` |
| Move catalogue and measurements | `camera_lab/SENSBLOX_CAMERA_BOOK.md` |
| The moves as data | `pipeline/camera/sens_moves.json` |
| Which move for which emotion (data) | `pipeline/camera/sens_emotions.json` |
| The labelled SensBlox shots behind it | `camera_lab/sensblox_emotion_shots.csv` |
| Player for three.js | `pipeline/web/lib/sens_cam.js` |
| Player for Blender | `pipeline/blender/sens_cam.py` |
| Check a camera plan | `pipeline/tools/camera_check/plan.mjs` |
| Compare a video with SensBlox | `pipeline/tools/camera_check/check.mjs` |
| See every move on a test set | `pipeline/web/camera_moves_demo.html` |
| Test that both players agree | `pipeline/tests/sens_cam_parity.py` |

In a Claude Code session on this repo, ask: "use the camera-director agent to plan the camera for Short #7".
Order of work: script-writer, clip-timer, camera-director, then animation.

## N0vix camera (not in use: on 27 December 2026 Harish asked for SensBlox moves only, for all Shorts)

| What | Where |
|---|---|
| The agent | `.claude/agents/n0vix-camera.md` |
| Rules and move catalogue | `camera_lab/N0VIX_CAMERA_BOOK.md` |
| Every shot with its numbers | `camera_lab/n0vix_shots.csv` |
| The moves as data | `pipeline/camera/n0vix_moves.json` |

Ask: "use the n0vix-camera agent to plan the camera for Short #11". Plan check: `plan.mjs ... --moves n0vix`. Video check: `check.mjs video.mp4 --ref n0vix`.
