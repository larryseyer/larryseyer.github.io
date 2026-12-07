---
title: "Troubleshooting and FAQ"
description: "Answers to the questions that come up most: missing presets, titles that vanish, transitions that don't play, and more."
slug: 17-troubleshooting
---

# 17. Troubleshooting and FAQ

## Installing

**I installed the pack but there are no LS presets in the Video Processor.**
ReaPack copies the files but can't add presets. Open *Actions > Show action list* and run **Larry Seyer Video Effects** once. The panel adds the 43 presets when it opens. You can also run *Larry Seyer Video Effects - Install or update presets*.

**The panel says it needs ReaImGui.**
Click *Yes* to open ReaPack on ReaImGui, install it, click *Apply*, restart REAPER and run the panel again. The effects themselves don't need ReaImGui; only the panel and the Multicam window do.

**I imported the repository, but nothing appeared.**
Importing only tells ReaPack where to look. Go to *Extensions > ReaPack > Browse packages*, find **Larry Seyer Video Effects**, right-click it, choose *Install* and click *Apply*.

**How do I update?**
*Extensions > ReaPack > Synchronize packages*, then open the panel (or the Multicam window) once. It updates the presets by itself.

## The panel

**The panel says "Select a track or an item to add and edit video effects."**
The panel works on what's selected. Click an item to work on that clip, or a track to work on everything on it.

**I clicked another item but the panel didn't follow.**
**Lock** is on. The second header row reads *Locked to ...* in color. Untick Lock.

**I picked an effect with an item selected, but it went on the track.**
That effect only works on a track (transitions, Split Screen). The panel put it on that item's track and showed a note saying so. Click an item to go back to editing its own effects.

**An effect shows "(not an LS effect)".**
That's another plug-in or Video Processor on the same item or track. The panel lists it but doesn't edit it. Open it with its own window.

**A control jumped back to its starting value.**
Double-clicking a control resets it to its default. Use REAPER's undo if that wasn't what you meant.

## Titles and graphics

**My title shows the words "Title | Subtitle".**
That's the starting text. Type your own in the panel's text box (or rename the item). `|` starts a new line.

**My title or callout is only partly visible.**
The edit cursor is probably inside the item's fade, where the animation is part way in. Move the cursor past the fade-in. If the fades are already doing a crossfade, set **Animate with** to **Manual**.

**I typed new title text but the Video window didn't change.**
While stopped, the Video window catches up about a third of a second after you stop typing. If it still doesn't, nudge the edit cursor.

**A still picture disappears after 5 seconds, or its effect starts over every 5 seconds.**
REAPER treats a picture as a 5-second clip. Adding any effect to the picture item through the panel makes it hold for the whole item. Title items made with an older version of the pack still start over every 5 seconds until you add an effect to them through the panel, which converts them.

**Two titles at the same time, and one is missing.**
A track shows one item at a time. Put overlapping graphics on separate tracks. The **+** buttons do that for you by using the first free Titles track.

**My picture-in-picture or border doesn't show the background I expect.**
The background comes from the tracks **behind** the effect. Check *Project Settings > Video > Track order* and make sure the foreground clip is on a track in front of the background.

**My wide clip shows as a band across a vertical project.**
That's how REAPER fits a different shape. Add **Reframe & Letterbox** to the clip.

## Transitions

**I put a transition on the track, but the cut is still hard.**
The two items need to overlap **and crossfade**: the first fades out and the second fades in across the overlap. The transition lasts exactly as long as the crossfade. Also check the transition's **Source** is *Item crossfades*.

**I want two different transitions on one track.**
One transition effect handles every crossfade on its track. Put the clips that need a different transition on another track with its own transition.

## Color

**Half my picture looks different.**
Color Grade's **Before/after split** is on. Turn it off (and always before rendering).

**My picture turned into a black and white mask.**
Isolate Color's **Show selection** or Green Screen Key's **Show matte** is on. Turn it off.

## Multicam

**The number keys don't switch cameras.**
They work while the Multicam window has focus. After you click in the Video window, the focus is there. Click the Multicam window, or assign the *Multicam camera 1* to *9* actions to the number keys (see [The multicam switcher](13-multicam.md)).

**A camera shows black or "no video".**
That camera's track has no video at that moment (it started late or stopped early).

**Line up by audio left a clip where it was.**
Its sound didn't match the reference clearly enough. A clip needs about five seconds of sound in common with the reference. Try another reference track, such as a board mix.

**My render shows all the cameras.**
The Multicam Switcher's **View** is set to *Switcher*. Close the Multicam window (which sets it back to *Program*) or set View to *Program*.

## Performance

**Playback stutters.**
Lower the preview resolution in the Video window, or switch the heavy effects off while you edit. See [Performance and rendering](15-performance-and-rendering.md).

**I changed a control during playback and it took a second to show.**
REAPER prepares frames ahead of the play position. Keyframes land on their exact frame.
