---
title: "Transitions on crossfades"
description: "How transitions work on a track's crossfades, and the five transition effects."
slug: 08-transitions
---

# 8. Transitions on crossfades

Transitions in this pack don't sit between two clips. You put a transition effect on a **track**, and from then on **every crossfade between items on that track becomes that transition**, lasting exactly as long as the crossfade. Make the overlap longer and the transition gets longer.

Here's the whole routine:

1. Put the two clips on the same track and slide the second one so it overlaps the first.
2. Make sure the overlap is a crossfade (the first item fades out while the second fades in across the overlap).
3. Select the track (or an item on it) and click a transition in the library. With an item selected, the panel puts the transition on that item's track and tells you so.
4. Play across the crossfade.

Because the transition belongs to the track, one effect covers every cut on it. If you want a different transition at one spot, put those clips on another track with its own transition.

Each transition has a **Source** setting. *Item crossfades* (the default) runs it on every crossfade on the track. *Manual* blends this track into the next track behind it instead, using **Manual progress**: 0 shows this track and 1 shows the track behind, so you keyframe it from 0 to 1 over the time you want the transition to take. **Reverse** plays it the other way.

The Multicam Switcher has its own set of transitions for camera switches; those are covered in [The multicam switcher](13-multicam.md).

**In this chapter:** [Dissolve & Dip](#dissolve-dip), [Flash, Glitch & Light Leak](#flash-glitch-light-leak), [Push & Slide](#push-slide), [Shape Wipe](#shape-wipe), [Zoom & Spin](#zoom-spin)

## Dissolve & Dip

![Halfway through a glowing additive dissolve from a snowy aurora night to a sunflower field, with the Dissolve & Dip style menu in the panel](images/transition-dissolve-dip.webp)
*Dissolve & Dip: cross dissolves, dips, blur and luma dissolves*

Put on a track: every crossfade between items on that track becomes this transition, lasting as long as the crossfade. Cross dissolve, dip to black, white or a color, additive, blur and luma dissolves.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transition: Dissolve & Dip`.

| Control | What it does | Range (default) |
|---|---|---|
| Style | Kind of dissolve. | Cross dissolve, Dip to black, Dip to white, Dip to color, Additive dissolve, Blur dissolve, Luma dissolve (default: Cross dissolve) |
| Smoothness | How the transition speeds up and slows down. | Linear, Smooth, Ease in, Ease out (default: Smooth) |
| Dip color | Color picker: click the swatch to choose the color. | any color (default #3399E6) |
| Source | Item crossfades: runs on every crossfade between items on this track. Manual: blends this track into the next track behind it using Manual progress. | Item crossfades, Manual (this track to the one behind) |
| Manual progress | Manual mode: 0 shows this track, 1 the track behind. Keyframe 0 to 1 over the transition. | 0 to 1 (0) |
| Reverse | Swap outgoing and incoming (use if a direction comes out backwards). | off/on (off) |

**Try this:**

- *Cross dissolve*: Style Cross dissolve.
- *Dip to black*: Style Dip to black.

**Tips:**

- Put this on the track. Overlap two items on that track (a crossfade); the transition lasts as long as the overlap.
- One instance handles every crossfade on the track. Use separate tracks for different transition styles.

## Flash, Glitch & Light Leak

![A warm light leak washing over a cut from a river to an autumn road, with the transition style in the panel](images/transition-flash-glitch-light-leak.webp)
*Flash, Glitch & Light Leak: flash, glitch, light leak and film burn transitions*

Put on a track: crossfades cut through a white flash, a digital glitch, a warm light leak or a film burn.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transition: Flash, Glitch & Light Leak`.

| Control | What it does | Range (default) |
|---|---|---|
| Style | Flash cuts through white; Glitch cuts with digital breakup; Light leak and Film burn add warm light. | Flash, Glitch, Light leak, Film burn (default: Flash) |
| Strength | Strength of the flash or light. | 0 to 1 (0.8) |
| Light color | Color picker: click the swatch to choose the color. | any color (default #FF9E40) |
| Source | Item crossfades: runs on every crossfade between items on this track. Manual: blends this track into the next track behind it using Manual progress. | Item crossfades, Manual (this track to the one behind) |
| Manual progress | Manual mode: 0 shows this track, 1 the track behind. Keyframe 0 to 1 over the transition. | 0 to 1 (0) |
| Reverse | Swap outgoing and incoming (use if a direction comes out backwards). | off/on (off) |

**Try this:**

- *White flash*: Style Flash.
- *Light leak*: Style Light leak.

**Tips:**

- Put this on the track. Overlap two items on that track (a crossfade); the transition lasts as long as the overlap.
- One instance handles every crossfade on the track. Use separate tracks for different transition styles.

## Push & Slide

![Halfway through a push to the left: a snowy northern lights scene sliding out as sunflowers push in, with motion blur](images/transition-push-slide.webp)
*Push & Slide: push, slide, split and squeeze in any direction*

Put on a track: crossfades become a push, slide, reveal, split or squeeze in any direction, with optional motion blur.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transition: Push & Slide`.

| Control | What it does | Range (default) |
|---|---|---|
| Style | Push moves both shots; Slide in covers; Slide out uncovers; Split opens like doors; Squeeze compresses. | Push, Slide in, Slide out, Split open, Squeeze (default: Push) |
| Direction | Direction the pictures move; the new shot enters from the opposite side (Left: it comes in from the right). | Left, Right, Up, Down (default: Left) |
| Motion blur | Motion blur during the move. | 0 to 1 (0.5) |
| Smoothness | How the transition speeds up and slows down. | Linear, Smooth, Ease in, Ease out (default: Smooth) |
| Source | Item crossfades: runs on every crossfade between items on this track. Manual: blends this track into the next track behind it using Manual progress. | Item crossfades, Manual (this track to the one behind) |
| Manual progress | Manual mode: 0 shows this track, 1 the track behind. Keyframe 0 to 1 over the transition. | 0 to 1 (0) |
| Reverse | Swap outgoing and incoming (use if a direction comes out backwards). | off/on (off) |

**Try this:**

- *Push left*: Style Push, Direction Left.
- *Slide up*: Style Slide in, Direction Up.

**Tips:**

- Put this on the track. Overlap two items on that track (a crossfade); the transition lasts as long as the overlap.
- One instance handles every crossfade on the track. Use separate tracks for different transition styles.

## Shape Wipe

![A circular wipe with a mint glowing edge revealing a river inside an autumn road shot, with the shape menu in the panel](images/transition-shape-wipe.webp)
*Shape Wipe: circle, box, diamond, clock, barn doors, angled and blinds wipes*

Put on a track: crossfades reveal the next shot through a growing circle, box, diamond, clock sweep, barn doors, angled wipe or blinds, with soft edges and an optional glowing border.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transition: Shape Wipe`.

Drag the wipe's center point on the panel's frame pad for circle, box and diamond wipes.

| Control | What it does | Range (default) |
|---|---|---|
| Shape | Shape of the reveal. | Circle, Box, Diamond, Clock, Barn doors (vertical), Barn doors (horizontal), Angled wipe, Blinds |
| Softness | Edge softness. | 0.002 to 0.5 (0.08) |
| Center X | Center, -1 left to 1 right. | -1 to 1 (0) |
| Center Y | Center, -1 top to 1 bottom. | -1 to 1 (0) |
| Angle | Angle for Angled wipe and Blinds, degrees. | -180 to 180 (0) |
| Blinds count | Number of blinds. | 2 to 40 (8) |
| Border | Glowing edge width (0 = none). | 0 to 0.05 (0) |
| Border color | Color picker: click the swatch to choose the color. | any color (default #FFD980) |
| Shrink instead of grow | Shrink from the edges instead of growing from the center. | off/on (off) |
| Source | Item crossfades: runs on every crossfade between items on this track. Manual: blends this track into the next track behind it using Manual progress. | Item crossfades, Manual (this track to the one behind) |
| Manual progress | Manual mode: 0 shows this track, 1 the track behind. Keyframe 0 to 1 over the transition. | 0 to 1 (0) |
| Reverse | Swap outgoing and incoming (use if a direction comes out backwards). | off/on (off) |

**Try this:**

- *Iris open*: Shape Circle, Softness 0.05.
- *Clock wipe*: Shape Clock.
- *Angled wipe with glowing edge*: Shape Angled wipe, Angle 30, Border 0.01.

**Tips:**

- Put this on the track. Overlap two items on that track (a crossfade); the transition lasts as long as the overlap.
- One instance handles every crossfade on the track. Use separate tracks for different transition styles.

## Zoom & Spin

![A spinning, blurred transition out of a sunflower field, with style, strength and blur in the panel](images/transition-zoom-spin.webp)
*Zoom & Spin: punchy zoom and spin transitions*

Put on a track: crossfades punch through with a zoom in, zoom out or spinning zoom, blurred at the peak for speed.

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transition: Zoom & Spin`.

| Control | What it does | Range (default) |
|---|---|---|
| Style | Zoom in through, zoom out, or spinning zoom. | Zoom in, Zoom out, Spin (default: Zoom in) |
| Strength | How far it zooms. | 0 to 1 (0.6) |
| Zoom blur | Zoom blur at the peak. | 0 to 1 (0.6) |
| Source | Item crossfades: runs on every crossfade between items on this track. Manual: blends this track into the next track behind it using Manual progress. | Item crossfades, Manual (this track to the one behind) |
| Manual progress | Manual mode: 0 shows this track, 1 the track behind. Keyframe 0 to 1 over the transition. | 0 to 1 (0) |
| Reverse | Swap outgoing and incoming (use if a direction comes out backwards). | off/on (off) |

**Try this:**

- *Punchy zoom-in*: Style Zoom in, Strength 0.6.

**Tips:**

- Put this on the track. Overlap two items on that track (a crossfade); the transition lasts as long as the overlap.
- One instance handles every crossfade on the track. Use separate tracks for different transition styles.
