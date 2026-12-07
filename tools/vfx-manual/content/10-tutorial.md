---
title: "The tutorial toolkit"
description: "Callouts, spotlight, magnifier and blurring anything private on screen."
slug: 10-tutorial
---

# 10. The tutorial toolkit

I make a lot of tutorial videos, and these four effects are the ones that used to send me to another program. Callout draws a box, an arrow and a label pointing at what matters. Spotlight dims everything except one area. Magnifier enlarges a small control in a lens. Blur or Pixelate Region hides anything private, like an email address or a password field.

Areas are drawn on the panel's **frame pad**: drag a region to move it and drag its corner square to resize it. Callout, Spotlight and Magnifier animate in and out over the item fades, the same as titles, so a callout eases in and out with its item. If you want one fully on regardless of the fades, set **Animate with** to *Manual* (and keyframe **Manual amount** if you want to drive it yourself). Blur or Pixelate Region has no fade animation; it covers its area for as long as it's there.

**+ Callout** at the top of the panel makes a callout item just like the title buttons do, with the text `Label` for you to replace.

**In this chapter:** [Blur or Pixelate Region](#blur-or-pixelate-region), [Callout](#callout), [Magnifier](#magnifier), [Spotlight](#spotlight)

## Blur or Pixelate Region

![A screen recording with a block of sliders pixelated out, with region, mode and strength controls in the panel](images/tutorial-blur-or-pixelate-region.webp)
*Blur or Pixelate Region: hide anything private on screen*

Hides part of the picture, such as an email address, serial number or face, with blur, pixelation or a solid box. Stack several to hide several things.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Tutorial: Blur or Pixelate Region`.

| Control | What it does | Range (default) |
|---|---|---|
| Area left | Hidden area, fractions of the frame (left, top, width, height). | 0 to 1 (0.4) |
| Area top | Same as the row above. | 0 to 1 (0.4) |
| Area width | Same as the row above. | 0.005 to 1 (0.2) |
| Area height | Same as the row above. | 0.005 to 1 (0.1) |
| Mode | Blur, pixelate or a solid box. | Blur, Pixelate, Solid box (default: Blur) |
| Strength | Blur or pixel size; 0.6 or more makes text unreadable. | 0 to 1 (0.6) |
| Shape | Rectangle, rounded or ellipse. Use Rectangle for areas that touch the frame edges. | Rectangle, Rounded, Ellipse (default: Rounded) |
| Edge softness | Edge softness, fraction of frame height. | 0 to 0.1 (0.004) |
| Box color | Color picker: click the swatch to choose the color. | any color (default #1A1A1A) |

**Try this:**

- *Hide an email address*: Area left 0.6, Area top 0.05, Area width 0.3, Area height 0.05, Mode Blur, Strength 0.8.

**Tips:**

- Stack several instances to hide several things.

## Callout

![A callout box with an arrow and a label reading The color wheels over a screen recording, with the callout controls in the panel](images/tutorial-callout.webp)
*Callout: a box, an arrow and a label pointing at what matters*

Labels a control in a screen recording: an outlined highlight box, an arrow and a label pill. The label text is the item name. Item fades animate it in and out.

**Goes on:** an item. If no item is selected when you pick it, the panel makes a title item for it. Preset name: `LS Tutorial: Callout`.

**Text:** from the item name, in the form `Label text`. Use `|` to start a new line.

The quickest way to make one is the **+ Callout** button. The *Box + arrow + badge* style adds a numbered badge, which is handy for step-by-step tutorials.

| Control | What it does | Range (default) |
|---|---|---|
| Box left | Highlight box rectangle, fractions of the frame (left, top, width, height). | 0 to 1 (0.08) |
| Box top | Same as the row above. | 0 to 1 (0.1) |
| Box width | Same as the row above. | 0.005 to 1 (0.18) |
| Box height | Same as the row above. | 0.005 to 1 (0.05) |
| Label X | Label pill center X, fraction of frame width. | 0 to 1 (0.45) |
| Label Y | Label pill center Y, fraction of frame height. | 0 to 1 (0.125) |
| Style | Which parts to draw. Badge only is a round pill sized for a short number; Box + arrow + badge points a numbered badge at the box. | Box + arrow + label, Arrow + label, Label only, Box only, Badge only, Box + arrow + badge (default: Box + arrow + label) |
| Text size | Label text height, fraction of frame height. | 0.01 to 0.12 (0.032) |
| Line width | Line width of the box, arrow and pill outline, fraction of frame height. | 0.0005 to 0.01 (0.0028) |
| Box rounding | Box corner rounding (0 square to 1 fully round). | 0 to 1 (0.25) |
| Accent | Color picker: click the swatch to choose the color. | any color (default #3DDEA8) |
| Label fill | Color picker: click the swatch to choose the color. | any color (default #0F1717) |
| Text | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Dim outside box | Darkens everything outside the box. | 0 to 1 (0) |
| Font | Lettering style. Each style uses a font that comes with your computer. | Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono, Heavy display (default: Clean sans) |
| Animation | Fade, Draw on (the arrow grows toward the target) or Pop. | None, Fade, Draw on, Pop (default: Draw on) |
| Animate with | Item fades or Manual amount. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 hidden, 1 shown. | 0 to 1 (1) |

**Try this:**

- *Point at a control*: Box left 0.08, Box top 0.1, Box width 0.18, Box height 0.05, Label X 0.45, Label Y 0.125. Item name: "Call Outs". Place the box over the control and the label beside it.
- *Numbered step*: Style Box + arrow + badge, Box left 0.08, Box top 0.1, Box width 0.18, Box height 0.05, Label X 0.32, Label Y 0.125. Item name: "1". One callout item per step, numbered 1, 2, 3.

**Tips:**

- Use the panel's + Callout button. The label text is the item name.
- The default colors are a mint outline and a dark pill; change them under Accent, Label fill and Text.
- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.
- The arrow runs from the label toward the box from any direction, so the label can sit on any side.

## Magnifier

![A round magnifier lens enlarging the color wheels in a screen recording, with zoom, size and border controls in the panel](images/tutorial-magnifier.webp)
*Magnifier: enlarge a small control in a round or square lens*

A zoom lens that shows a small detail enlarged somewhere else on screen, with a marker on the original spot and an optional connecting line. Item fades animate it.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Tutorial: Magnifier`.

| Control | What it does | Range (default) |
|---|---|---|
| Detail X | Spot to magnify X, fraction of frame width. | 0 to 1 (0.3) |
| Detail Y | Spot to magnify Y, fraction of frame height. | 0 to 1 (0.3) |
| Lens X | Where the lens appears X. | 0 to 1 (0.7) |
| Lens Y | Where the lens appears Y. | 0 to 1 (0.5) |
| Lens size | Lens diameter, fraction of frame height. | 0.05 to 1 (0.35) |
| Zoom | Magnification. | 1 to 8 (2.5) |
| Shape | Circle or rounded square. | Circle, Rounded square (default: Circle) |
| Border width | Border width, fraction of frame height. | 0 to 0.03 (0.004) |
| Border color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Shadow | Lens shadow. | 0 to 1 (0.5) |
| Mark the detail | Circles the original spot and draws a line to the lens. | off/on (on) |
| Animate with | Item fades or Manual amount. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 hidden, 1 shown. | 0 to 1 (1) |

**Try this:**

- *Enlarge a small knob*: Detail X 0.3, Detail Y 0.4, Lens X 0.7, Lens Y 0.5, Lens size 0.35, Zoom 3.

**Tips:**

- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.

## Spotlight

![A screen recording dimmed and blurred except a rounded box around the color wheels, with the Spotlight controls in the panel](images/tutorial-spotlight.webp)
*Spotlight: dim and blur everything except one area*

Dims and optionally blurs everything except one area, with an outline around it, to pull attention to a control or part of the screen. Item fades animate it.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Tutorial: Spotlight`.

| Control | What it does | Range (default) |
|---|---|---|
| Area left | Spotlight area, fractions of the frame (left, top, width, height). | 0 to 1 (0.3) |
| Area top | Same as the row above. | 0 to 1 (0.3) |
| Area width | Same as the row above. | 0.01 to 1 (0.4) |
| Area height | Same as the row above. | 0.01 to 1 (0.3) |
| Shape | Rectangle, rounded or ellipse. | Rectangle, Rounded, Ellipse (default: Rounded) |
| Rounding | Rounding for the Rounded shape. | 0 to 1 (0.15) |
| Edge softness | Edge softness, fraction of frame height. | 0 to 0.2 (0.01) |
| Dim outside | Darkness outside the area. | 0 to 1 (0.6) |
| Blur outside | Blur outside the area (slower at 4K). | 0 to 1 (0) |
| Outline width | Outline width, fraction of frame height (0 = none). | 0 to 0.02 (0.003) |
| Outline color | Color picker: click the swatch to choose the color. | any color (default #3DDEA8) |
| Animate with | Item fades or Manual amount. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 off, 1 full. | 0 to 1 (1) |

**Try this:**

- *Focus on one panel*: Area left 0.1, Area top 0.15, Area width 0.35, Area height 0.4, Shape Rounded, Dim outside 0.6.

**Tips:**

- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.
