---
title: "Color: grading and looks"
description: "Color wheels, curves, hue curves, isolating one color, one-knob looks and vignettes."
slug: 06-color
---

# 6. Color: grading and looks

This is the group I use on almost every video. Color Grade is the main tool: lift, gamma, gain and offset wheels plus the usual temperature, tint, contrast and saturation controls. Curves and Hue Curves give you curve editors right in the panel, Isolate Color keeps one color and drains the rest, Looks gives you a finished look from one menu, and Vignette pulls the eye toward the middle.

All six can go on an item (just that clip) or a track (everything on it). A grade on a track is a quick way to match a whole camera.

Keep grades subtle. Small moves on the wheels go a long way, and the before/after split in Color Grade is the honest way to check what you've done.

**In this chapter:** [Color Grade](#color-grade), [Curves](#curves), [Hue Curves](#hue-curves), [Isolate Color](#isolate-color), [Looks](#looks), [Vignette](#vignette)

## Color Grade

![A river at sunset with a before/after split line: the left half untouched, the right half warmer; the panel shows four color wheels and primary controls](images/color-color-grade.webp)
*Color Grade: lift, gamma, gain and offset wheels with a before/after split*

![Before and after split of the Color Grade effect: the left half untouched, the right half with the effect](images/color-color-grade-before-after.webp)
*Color Grade: before and after*

Primary color grading: lift, gamma, gain and offset wheels, temperature and tint, contrast with pivot, saturation, vibrance, exposure, shadows and highlights, with a before/after split.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Color Grade`.

The wheels are drawn right in the panel. Drag the dot to push a color into the shadows, midtones or highlights. Hold **Shift** for finer moves, and double-click a wheel to center it. The slider under each wheel is its master. The before/after split compares only this effect's input and output, so other effects on the clip show on both halves. Turn the split off before you render.

| Control | What it does | Range (default) |
|---|---|---|
| Lift | Lift wheel: color of the shadows. The wheel's red, green and blue values are offsets; pushing toward one color raises it and lowers the others. | -0.5 to 0.5 each |
| Lift master | Raises (positive) or lowers the black level. | -0.5 to 0.5 (0) |
| Gamma | Gamma wheel: color of the midtones. | -1 to 1 each |
| Gamma master | Brightens (positive) or darkens the midtones. | -1 to 1 (0) |
| Gain | Gain wheel: color of the highlights. | -0.5 to 0.5 each |
| Gain master | Overall brightness multiplier (1 = unchanged). | 0 to 2 (1) |
| Offset | Offset wheel: shifts all tones equally. | -0.2 to 0.2 each |
| Offset master | Shifts everything brighter or darker. | -0.2 to 0.2 (0) |
| Contrast | 1 unchanged; above 1 more contrast. | 0 to 2 (1) |
| Pivot | Tone that contrast pivots around (0.435 is video mid-gray). | 0 to 1 (0.435) |
| Saturation | Saturation; 0 is black and white. | 0 to 2 (1) |
| Vibrance | Boosts muted colors more than strong ones, protecting skin tones. | -1 to 1 (0) |
| Temperature | Negative cooler (blue), positive warmer (orange). | -1 to 1 (0) |
| Tint | Negative green, positive magenta. | -1 to 1 (0) |
| Hue rotate | Rotates every color around the color wheel, in degrees. | -180 to 180 (0) |
| Exposure (stops) | Brightness in photographic stops. | -3 to 3 (0) |
| Shadows | Lifts (positive) or deepens dark areas only. | -1 to 1 (0) |
| Highlights | Recovers (negative) or boosts bright areas. | -1 to 1 (0) |
| Mix | Blend with the original (1 = full effect). | 0 to 1 (1) |
| Before/after split | Shows this effect's input on the left half for comparison (looks and effects before or after Color Grade show on both halves). Turn off before rendering. | off/on (off) |

**Try this:**

- *Warm stage look*: Temperature 0.25, Saturation 1.1, Contrast 1.1.
- *Teal shadows, warm highlights*: Lift red -0.02, Lift blue 0.04, Gain red 0.06, Gain blue -0.05, Contrast 1.1.
- *Rescue a dark recording*: Exposure (stops) 0.5, Shadows 0.3.

**Tips:**

- Temperature, tint, contrast, exposure and the wheels are very fast. Hue rotate and vibrance are slower at 4K.
- Subtle: temperature 0.1-0.2, saturation 1.05-1.15. Strong: temperature 0.4, saturation 1.3.

## Curves

![An autumn vineyard with more contrast and warmer highlights; the panel shows the curve editor](images/color-curves.webp)
*Curves: master and red, green and blue curve editors*

![Before and after split of the Curves effect: the left half untouched, the right half with the effect](images/color-curves-before-after.webp)
*Curves: before and after*

Custom curves: a master curve plus red, green and blue curves, each with seven points you drag in the panel.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Curves`.

The panel shows a curve editor with Master, Red, Green and Blue tabs and seven points on each curve. Drag a point up or down, and double-click a point to reset it.

| Control | What it does | Range (default) |
|---|---|---|
| Master | Each curve has seven points at input 0%, 17%, 33%, 50%, 67%, 83%, 100%; a point's value is the output (0..1). Equal values mean no change. | 0 to 1 each |
| Red | The red curve, seven points as above. | 0 to 1 each |
| Green | The green curve, seven points as above. | 0 to 1 each |
| Blue | The blue curve, seven points as above. | 0 to 1 each |
| Mix | Blend with the original. | 0 to 1 (1) |

**Try this:**

- *Gentle S-curve*: Master 17% 0.12, Master 33% 0.29, Master 67% 0.71, Master 83% 0.88.
- *Faded blacks*: Master 0% 0.08.
- *Warmer highlights*: Red 83% 0.86, Red 100% 1, Blue 83% 0.8, Blue 100% 0.95.

**Tips:**

- The channel curves (red, green, blue) are applied first, then the master curve.

## Hue Curves

![A sunset meadow with oranges pushed toward red; the panel shows the hue curve editor](images/color-hue-curves.webp)
*Hue Curves: change hue, saturation and brightness by color*

![Before and after split of the Hue Curves effect: the left half untouched, the right half with the effect](images/color-hue-curves-before-after.webp)
*Hue Curves: before and after*

Hue curves: shift the hue, saturation or brightness of each color range separately, plus saturation by brightness.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Hue Curves`.

The panel shows a hue curve editor with Hue vs Hue shift, Hue vs Saturation and Hue vs Brightness tabs, six points each. Drag points up or down to change one color range at a time, and double-click a point to reset it.

| Control | What it does | Range (default) |
|---|---|---|
| Hue vs Hue shift | Hue shift in degrees for each color range: index 0 red, 1 yellow, 2 green, 3 cyan, 4 blue, 5 magenta. | -60 to 60 each |
| Hue vs Saturation | Saturation multiplier per color range (same order; 1 unchanged). | 0 to 2 each |
| Hue vs Brightness | Brightness offset per color range (same order). | -0.3 to 0.3 each |
| Shadow saturation | Saturation of dark areas. | 0 to 2 (1) |
| Midtone saturation | Saturation of midtones. | 0 to 2 (1) |
| Highlight saturation | Saturation of bright areas. | 0 to 2 (1) |
| Mix | Blend with the original. | 0 to 1 (1) |

**Try this:**

- *Calm down greens*: Green saturation 0.4.
- *Push oranges toward red*: Yellow hue shift -10.
- *Desaturate the shadows*: Shadow saturation 0.4.

## Isolate Color

![A red and yellow striped hot-air balloon staying in color while the cloudy sky turns gray, with the Isolate Color controls in the panel](images/color-isolate-color.webp)
*Isolate Color: keep one color and turn the rest black and white*

![Before and after split of the Isolate Color effect: the left half untouched, the right half with the effect](images/color-isolate-color-before-after.webp)
*Isolate Color: before and after*

Picks one color range and changes it on its own, or keeps it while the rest of the picture goes black and white for a color-pop look.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Isolate Color`.

| Control | What it does | Range (default) |
|---|---|---|
| Hue | Color to select in degrees: 0 red, 30 orange, 60 yellow, 120 green, 180 cyan, 240 blue, 300 magenta. | 0 to 360 (0) |
| Hue width | How wide a range of hues counts as selected. | 2 to 180 (30) |
| Softness | Softness of the selection edge in degrees. | 0 to 90 (20) |
| Min saturation | Ignore pale colors below this saturation. | 0 to 1 (0.2) |
| Min brightness | Ignore pixels darker than this. | 0 to 1 (0) |
| Max brightness | Ignore pixels brighter than this. | 0 to 1 (1) |
| Inside hue shift | Hue shift for the selected color. | -180 to 180 (0) |
| Inside saturation | Saturation of the selected color. | 0 to 2 (1.2) |
| Inside brightness | Brightness change for the selected color. | -0.5 to 0.5 (0) |
| Outside saturation | Saturation of everything else: 0 makes it black and white (color pop). | 0 to 2 (0) |
| Outside brightness | Brightness change for everything else. | -0.5 to 0.5 (0) |
| Invert selection | Swap selected and unselected. | off/on (off) |
| Show selection | Shows the selection in white. Turn off before rendering. | off/on (off) |
| Mix | Blend with the original. | 0 to 1 (1) |

**Try this:**

- *Color pop: keep only reds*: Hue 0, Hue width 30, Outside saturation 0.
- *Turn a red guitar blue*: Hue 0, Hue width 40, Inside hue shift -120, Outside saturation 1.

**Tips:**

- Turn on Show selection while adjusting Hue, Hue width and Min saturation.

## Looks

![A sunlit river turned into high-contrast black and white by the Noir look, with the look menu and amount in the panel](images/color-looks.webp)
*Looks: twelve one-knob looks, from black and white to duotone*

![Before and after split of the Looks effect: the left half untouched, the right half with the effect](images/color-looks-before-after.webp)
*Looks: before and after*

One-knob film and music-video looks: black and white, sepia, teal and orange, warm film, cool night, bleach bypass, faded vintage, cross process, punch, golden hour, noir and duotone.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Looks`.

| Control | What it does | Range (default) |
|---|---|---|
| Look | The look. | Black & White, Sepia, Teal & Orange, Warm Film, Cool Night, Bleach Bypass, Faded Vintage, Cross Process, Punch, Golden Hour, Noir, Duotone (default: Teal & Orange) |
| Amount | Blend with the original. | 0 to 1 (1) |
| Contrast | Contrast multiplier for the look. | 0 to 2 (1) |
| B&W red weight | Black and white mix: how much red contributes (used by Black & White, Sepia and Noir). | -1 to 2 (0.3) |
| B&W green weight | How much green contributes. | -1 to 2 (0.59) |
| B&W blue weight | How much blue contributes. | -1 to 2 (0.11) |
| Duotone shadows | Color picker: click the swatch to choose the color. | any color (default #14124C) |
| Duotone highlights | Color picker: click the swatch to choose the color. | any color (default #FFC773) |

**Try this:**

- *Teal and orange*: Look Teal & Orange.
- *Black and white*: Look Black & White.
- *Duotone in brand colors*: Look Duotone, Duotone shadow red 0.05, Duotone shadow green 0.1, Duotone shadow blue 0.12, Duotone highlight red 0.24, Duotone highlight green 0.87, Duotone highlight blue 0.66.

## Vignette

![Sunflowers with darkened edges from the Vignette effect, with size, softness and roundness in the panel](images/color-vignette.webp)
*Vignette: darken or tint the edges to pull the eye in*

![Before and after split of the Vignette effect: the left half untouched, the right half with the effect](images/color-vignette-before-after.webp)
*Vignette: before and after*

Darkens (or tints) the edges of the frame to pull the eye to the center, with adjustable size, softness, shape and center.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Color: Vignette`.

| Control | What it does | Range (default) |
|---|---|---|
| Amount | Strength at the edges. | 0 to 1 (0.5) |
| Size | Where the darkening is complete; 1 reaches the edges. | 0.1 to 2 (1) |
| Softness | Width of the transition. | 0.01 to 1 (0.7) |
| Roundness | 0 follows the frame shape, 1 is circular. | 0 to 1 (0.5) |
| Center X | Center, -1 left to 1 right. | -1 to 1 (0) |
| Center Y | Center, -1 top to 1 bottom. | -1 to 1 (0) |
| Color | Color picker: click the swatch to choose the color. | any color (default #000000) |

**Try this:**

- *Subtle*: Amount 0.35.
- *White dreamy edges*: Color red 1, Color green 1, Color blue 1, Amount 0.5.
