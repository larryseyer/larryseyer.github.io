---
title: "How the pack works"
description: "Presets, items and tracks, layers, fades, still pictures, vertical video and fonts: the rules every effect follows."
slug: 03-how-it-works
---

# 3. How the pack works

A handful of rules apply to every effect in the pack. Once these make sense, the rest of the manual is just details.

## Every effect is a preset

Each effect is an ordinary REAPER **Video Processor** preset named `LS <Group>: <Title>`, for example `LS Transform: Border & Shadow` or `LS Tutorial: Spotlight`. The effect's code is stored inside the preset itself.

That has a few nice results:

- A project renders the same on **any computer that has the presets**, with or without the control panel open.
- You don't need the panel to use an effect. Add a Video Processor to an item or track, open its preset list and choose any **LS** entry. The panel recognizes it as an LS effect the next time you select that item or track.
- An effect in a project keeps working even if you never open the panel again.

The control panel ([chapter 4](04-control-panel.md)) is the comfortable way to work: color wheels, curve editors, a frame you drag positions on, and a keyframe button beside every control. But underneath, it's always just setting a Video Processor's controls.

## Items and tracks

- An effect on an **item** changes only that clip.
- An effect on a **track** changes everything on the track. Overlays and transitions on a track also work with the tracks behind it.

Most effects can go on either. A few only make sense on one:

- **Only on a track:** the five transitions, Split Screen, Multicam Camera and Multicam Switcher.
- **Only on an item:** Lower Third, Title & Subtitle, Scrolling Credits and Callout, because they take their text from the item's name.

The panel handles this for you. Pick a track-only effect with an item selected and it goes on that item's track, with a note saying so. Pick a title or callout with no item selected and the panel makes a title item for it.

When there are several effects on one item or track, they run **top to bottom** in the list, so put color correction before titles or borders. An item's effects run before its track's effects, which means an item's effects travel with that clip through a transition (a blurred area stays on its clip while it slides out).

## One item at a time per track

Where items overlap on a track, REAPER shows only one of them, unless a transition effect is on that track. So graphics that overlap in time, like a lower third and a callout, need **separate tracks**. That's why the **+** buttons look for a Titles track that's free at that moment and add another one only when they're all busy.

## Layers: which track is in front

REAPER shows one picture per track at a time and stacks tracks into layers. *Project Settings > Video > Track order* decides whether the **top** or the **bottom** track is in front. REAPER's default is the top track in front.

Effects that shrink, place or frame a picture (picture-in-picture, Border & Shadow, Transform and others) draw the tracks behind them in the space around the picture. So put the foreground clip on a track in front of the background. The panel's **+** buttons put new title tracks on the correct side for either Track order setting.

## Fades drive the animation

Titles, lower thirds, callouts, picture-in-picture, Zoom to Region, Spotlight and Magnifier **animate in over the item's fade-in and out over its fade-out**. Make the fade longer for a slower entrance. Where the edit cursor sits inside a fade, you'll see the effect part way in, which is expected.

The fades don't fade the picture by themselves. With these effects they only drive the animation, and on a track with a transition they drive the transition. A fade of zero means no animation at that end. Scrolling Credits ignores fades and rolls over its own Duration.

If you want one of these fully on regardless of the fades (for example, when the fades are already doing a crossfade), set **Animate with** to **Manual**. Then **Manual amount** controls it, and you can keyframe that.

Transitions work the same way but on **crossfades**: a transition on a track plays on every crossfade between items on that track, for exactly the length of the crossfade. See [Transitions on crossfades](08-transitions.md).

## Text comes from the item name

Lower Third, Title & Subtitle, Scrolling Credits and Callout read their text from the **item name**. Type `|` to start a new line, so `Jane Doe | Director` puts *Director* under the name. The panel gives you a text box for this when one of these effects is selected.

## Still pictures

REAPER treats a still picture (PNG or JPG) as a 5-second clip. With *Loop source* off it disappears after 5 seconds, and with it on, any effect that moves over time starts over every 5 seconds.

When you add an effect to a picture item, the panel makes the picture **hold for the whole item** with one continuous clock (it wraps the file in a long section of itself). That way Pan & Zoom and Scrolling Credits run once, from start to end. Title items made by the **+** buttons are built that way from the start. GIF and WebP pictures can be animated, so the panel leaves those alone.

## Vertical and square projects

REAPER fits a clip of a different shape inside the frame with bars. A wide clip in a 1080x1920 project shows as a band across the middle. Add **Reframe & Letterbox** to the clip to fill the frame and choose which part shows.

Every position and size in these effects is a fraction of the frame, so the same settings work at 1920x1080, 3840x2160 or 1080x1920.

## Fonts

The Font menus name styles: Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono and Heavy display. Each style uses a font that comes with your computer's operating system, picked when the panel installs the presets on that computer.

## Changes during playback

REAPER prepares video frames a little ahead of the play position. So a control you change **while playing** (ticking Freeze, for example) shows up about a second later. Keyframes take effect on their exact frame, so use those when timing matters.
