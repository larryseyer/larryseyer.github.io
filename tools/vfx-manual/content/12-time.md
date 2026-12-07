---
title: "Time: freeze and stutter"
description: "Freeze frames and stop-motion stutter."
slug: 12-time
---

# 12. Time: freeze and stutter

There's one effect here, and it's a useful one: freeze a frame, or make the picture stutter like stop-motion.

REAPER prepares video frames a little ahead of the play position, so if you switch Freeze on while the project is playing, you'll see it about a second later. To freeze on an exact frame, keyframe it instead (see [Keyframes and automation](14-keyframes.md)).

**In this chapter:** [Freeze & Stutter](#freeze-stutter)

## Freeze & Stutter

![A frozen frame of a hot-air balloon in the clouds with a lower third on top, with the Freeze checkbox and Stutter control in the panel](images/time-freeze-stutter.webp)
*Freeze & Stutter: freeze frames and stop-motion stutter*

Freeze holds the picture from the moment it switches on (automate it for freeze frames). Stutter holds every frame for several frames for a choppy, stop-motion feel.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Time: Freeze & Stutter`.

Switching Freeze on during playback shows up about a second later, because REAPER has already prepared the next frames. Keyframe it to freeze on an exact frame.

| Control | What it does | Range (default) |
|---|---|---|
| Freeze | Turn on (keyframe it) to hold the current picture. Ticked during playback it holds about a second later (REAPER prepares frames ahead); a keyframe holds the exact frame. | off/on (off) |
| Stutter (hold frames) | Holds each frame for this many frames (1 = off). | 1 to 30 (1) |

**Try this:**

- *Freeze frame*: Freeze 1. Keyframe Freeze from 0 to 1 at the moment to hold, and back to 0 to release.
