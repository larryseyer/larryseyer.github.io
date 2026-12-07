---
title: "Known limitations"
description: "What version 1.1.8 doesn't do yet, and the few things still being checked."
slug: 18-known-limitations
---

# 18. Known limitations

I'd rather tell you about these than have you find them the hard way. This is the honest list for version 1.1.8.

## Things that work this way on purpose

- **Changes made during playback show about a second late.** REAPER prepares video frames ahead of the play position. Use keyframes when the timing has to be exact (for example, freezing on a frame).
- **Jumping into the middle of a multicam transition shows a straight cut.** Transitions play and render in order; play through them to see them.
- **Track-only effects.** Transitions, Split Screen, Multicam Camera and Multicam Switcher only work on a track. With an item selected, the panel puts them on that item's track and says so.
- **Vertical projects don't reframe automatically.** A wide clip in a vertical project shows as REAPER fits it, as a band across the middle, until you add Reframe & Letterbox.
- **Color Grade's before/after split** compares only Color Grade's own input and output, so other effects on the clip show on both halves.
- **There's no preset saving in the panel.** The 43 LS presets are the starting points. To keep settings you like, save them in a project or track template, or save your own preset from REAPER's preset menu in the **FX window**. Don't start your own preset's name with *LS* and a group name (like `LS Color: ...`), because the pack's installer manages presets named that way.

## Older projects

- **Multicam projects cut before version 1.1.7** are converted when the Multicam window opens. Some of their dissolves can come back as plain cuts, so check the transitions after converting. This won't be changed.
- **Title items made before version 1.1.8** still start over every 5 seconds (for example, Scrolling Credits restarts). Adding any effect to such an item through the panel converts it.

## Still being looked at

These were reported or noticed while making the tutorials and are on the to-do list:

- **Callout's "Dim outside box"** with a rounded box leaves the four corners just outside the rounded outline undimmed, and can draw a faint horizontal line across the frame at the box's bottom edge.
- **Picture-in-Picture & Logo in projects set to stretch items to the project size:** a logo can come out smaller than in other projects, because REAPER pads the logo picture to the frame shape.
- **Reframe & Letterbox, Film Look and Beat Pulse on still pictures** may show a slight wobble when they move. (Pan & Zoom and Zoom to Region were fixed for this in 1.1.4.)
- **Dragging a fade handle** was once seen to make Spotlight or Picture-in-Picture flicker off in the Video window. It couldn't be reproduced; it's most likely the preview frame sitting inside the fade, where the effect is meant to be partly faded.
- **Clicking library group headers very quickly** was once seen to drop the second click. It hasn't been reproduced with a real mouse.
- **Lining up by audio** has been tested on many kinds of recordings, but not yet on every kind of real room. If a clip stays put, try a cleaner reference such as a board mix.
- **Long clips that drift:** when a camera's clock drifts more than 10 ms over a clip, the clip is lined up at its middle and the drift is reported. The pack doesn't correct the drift by changing the clip's speed.

If you find something else, please open an issue on the [GitHub page](https://github.com/larryseyer/larry-seyer-video-effects/issues).
