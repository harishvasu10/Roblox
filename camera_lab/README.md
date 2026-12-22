# camera_lab: the camera agent

| What | Where |
|---|---|
| The agent | `.claude/agents/camera-director.md` |
| Move catalogue and measurements | `camera_lab/SENSBLOX_CAMERA_BOOK.md` |
| The moves as data | `pipeline/camera/sens_moves.json` |
| Player for three.js | `pipeline/web/lib/sens_cam.js` |
| Player for Blender | `pipeline/blender/sens_cam.py` |
| Check a camera plan | `pipeline/tools/camera_check/plan.mjs` |
| Compare a video with SensBlox | `pipeline/tools/camera_check/check.mjs` |
| See every move on a test set | `pipeline/web/camera_moves_demo.html` |
| Test that both players agree | `pipeline/tests/sens_cam_parity.py` |

In a Claude Code session on this repo, ask: "use the camera-director agent to plan the camera for Short #7".
Order of work: script-writer, clip-timer, camera-director, then animation.
