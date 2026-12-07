---
title: "Performance and rendering"
description: "Which effects are heavy, how to keep playback smooth, and the preview switches to turn off before you render."
slug: 15-performance-and-rendering
---

# 15. Performance and rendering

## Keeping playback smooth

Most effects in the pack are light. The ones that work on every pixel of every frame are slower, especially at 4K:

- Color Grade, when you use **Hue rotate** or **Vibrance** (the wheels, temperature, tint, contrast and exposure are very fast)
- Hue Curves
- Isolate Color
- Looks
- Sharpen & Soften
- Green Screen Key
- Blend Modes
- the **Luma dissolve** style of Dissolve & Dip, and Shape Wipe

If playback stutters while you're editing:

- **Lower the preview resolution** in REAPER's Video window. That only affects the preview, not the render.
- **Switch heavy effects off** with their checkbox in the panel's effect list while you cut, and back on before the final render.

Multiview Camera Select's **Sharpen** control also costs speed at 4K. Leave it at 0 until you need it.

## Before you render

A few controls exist only to help you set things up. They're all **off by default**, but if you turned one on, turn it off before rendering, or it will show up in the video:

| Effect | Control | What it shows |
|---|---|---|
| Color Grade | Before/after split | The original on the left half of the picture |
| Isolate Color | Show selection | The selected color as white |
| Zoom to Region | Show region outline | The outline of the zoom region |
| Green Screen Key | Show matte | The key as black and white |
| Multicam Switcher | View | *Switcher* shows every camera; *Program* is the edit |

The Multicam window sets the switcher back to **Program** when you close it, so if you close the window before rendering you're covered. The Multicam Clicks effect lives in REAPER's Monitoring FX and never renders.

## Rendering

Render the way you always do in REAPER (*File > Render*). The effects are ordinary Video Processor presets, so they render like any other Video Processor. You don't need the control panel open, and anyone with the presets installed can render the project and get the same result.

A quick check before a long render: render a short section with your titles, transitions and anything keyframed, and watch it through. Keyframes land on their exact frames in a render even if a change you made during playback looked a little late in the preview.

## Projects on another computer

To open a project on another computer, install the pack there and run the panel once so the presets are added (see [Installing and updating](02-installing.md)). Font styles are matched to that computer's own fonts when the presets are installed, so titles keep their style.
