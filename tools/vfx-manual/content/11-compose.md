---
title: "Compose: keying, blending and split screens"
description: "Green screen keying, blend modes and split-screen layouts."
slug: 11-compose
---

# 11. Compose: keying, blending and split screens

These three effects combine pictures. Green Screen Key removes a green or blue background so the tracks behind show through. Blend Modes blends a clip with the tracks behind it. Split Screen lays several tracks out side by side or in a grid.

Split Screen works on a whole track, so the panel puts it on a track even if you have an item selected, and it tells you when it does.

**In this chapter:** [Blend Modes](#blend-modes), [Green Screen Key](#green-screen-key), [Split Screen](#split-screen)

## Blend Modes

![A warm light leak blended over an autumn road with the Screen blend mode, with the mode menu and opacity in the panel](images/compose-blend-modes.webp)
*Blend Modes: eleven modes, from Screen and Multiply to Difference*

Blends this layer over the tracks behind it like a photo editor layer: multiply, screen, overlay, soft light, add, subtract, difference, lighten, darken and color dodge.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Compose: Blend Modes`.

| Control | What it does | Range (default) |
|---|---|---|
| Blend mode | How this layer combines with the tracks behind it. | Normal, Multiply, Screen, Overlay, Soft light, Add, Subtract, Difference, Lighten, Darken, Color dodge (default: Screen) |
| Opacity | Layer opacity. | 0 to 1 (1) |

**Try this:**

- *Light leak overlay*: Blend mode Screen, Opacity 0.8. Put on a track holding a light-leak clip, above the footage.

**Tips:**

- Put this on the track in front; it blends that track's video over everything behind it.

## Green Screen Key

![A hot-air balloon shot on green keyed over a pastel cloudy sky, with tolerance, softness, choke and spill controls in the panel](images/compose-green-screen-key.webp)
*Green Screen Key: key out green or blue, with spill removal and a crop matte*

Removes a green or blue backdrop (or any picked color) and puts this clip over the tracks behind it, with spill suppression, edge control and a garbage matte crop.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Compose: Green Screen Key`.

| Control | What it does | Range (default) |
|---|---|---|
| Key color | Backdrop color to remove. | Green, Blue, Custom hue (default: Green) |
| Custom hue | Custom hue in degrees (used with Custom hue). | 0 to 360 (120) |
| Tolerance | Raise if backdrop color remains; lower if the subject gets holes. | 0 to 1 (0.12) |
| Softness | Edge softness of the key. | 0.005 to 1 (0.12) |
| Edge choke | Above 1 tightens edges. | 0.25 to 4 (1) |
| Spill removal | Removes backdrop color reflected on the subject. | 0 to 1 (0.7) |
| Crop left | Garbage matte: crop away parts outside the backdrop. | 0 to 0.5 (0) |
| Crop right | Same as the row above. | 0 to 0.5 (0) |
| Crop top | Same as the row above. | 0 to 0.5 (0) |
| Crop bottom | Same as the row above. | 0 to 0.5 (0) |
| Show matte | Shows the key as black and white. Turn off before rendering. | off/on (off) |

**Try this:**

- *Standard green screen*: Key color Green. Put on the green-screen clip on a track in front of the new background.

## Split Screen

![Three clips in a one large plus two small split screen with rounded corners and gaps, with the layout controls in the panel](images/compose-split-screen.webp)
*Split Screen: side by side, stacked, 2x2, three columns or one large + two small*

Arranges this track and the tracks behind it side by side, stacked, one large with two small, a 2x2 grid or three columns, with gaps, rounded corners and per-panel framing.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Compose: Split Screen`.

Split Screen goes on a track. If you pick it with an item selected, the panel adds it to that item's track and tells you so.

| Control | What it does | Range (default) |
|---|---|---|
| Layout | Panel arrangement. | Side by side, Stacked, One large + two small, 2x2 grid, Three columns (default: Side by side) |
| Split position | Where two-panel layouts divide. | 0.2 to 0.8 (0.5) |
| Gap | Gap between panels, fraction of frame height. | 0 to 0.05 (0.008) |
| Outer margin | Outer margin, fraction of frame height. | 0 to 0.1 (0) |
| Corner radius | Panel corner rounding. | 0 to 0.2 (0) |
| Gap color | Color picker: click the swatch to choose the color. | any color (default #0D0D0F) |
| Panel 1 pan | Which part of the source shows in its panel, -1..1 (along the cropped direction). | -1 to 1 (0) |
| Panel 2 pan | Same as the row above. | -1 to 1 (0) |
| Panel 3 pan | Same as the row above. | -1 to 1 (0) |
| Panel 4 pan | Same as the row above. | -1 to 1 (0) |
| Zoom | Zoom inside every panel. | 1 to 3 (1) |

**Try this:**

- *Two cameras side by side*: Layout Side by side, Gap 0.008. Put on the front video track; the track directly behind it supplies panel 2.

**Tips:**

- Panel 1 is this track; panels 2-4 are the next tracks behind it that have video.
