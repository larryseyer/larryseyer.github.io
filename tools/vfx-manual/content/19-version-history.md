---
title: "Version history"
description: "What changed in each release, from 1.0.0 to 1.1.8."
slug: 19-version-history
---

# 19. Version history

Dates are US Central time. ReaPack shows the same notes when you update.

## 1.1.8 (November 22, 2026)

- The **+ Lower third**, **+ Title** and **+ Callout** buttons reuse a free Titles track and select the new item, and Lock stays off.
- Long item names no longer push the header buttons away. The header is now two rows, and long names end in "..." with the full name on hover.
- The panel reopens where it was.
- Library search finds effects by group name, description and extra keywords.
- Still pictures hold for the whole item, so Scrolling Credits and Pan & Zoom no longer restart every 5 seconds.
- Logo borders in Picture-in-Picture & Logo follow the logo's transparency.
- Echo Trails keeps the picture's brightness and starts fresh after a cursor jump.
- Callout has a new *Box + arrow + badge* style for numbered steps.
- Font menus name styles and use each computer's own fonts.
- Glitch is stronger by default.

## 1.1.7 (November 21, 2026)

- Multicam: each cut now carries its transition in its Camera envelope point, so dragging, copying or deleting a cut in the arrange view keeps its transition, with or without the Multicam window open. Projects cut with earlier versions are converted when the Multicam window opens.

## 1.1.6 (November 21, 2026)

- Multicam: portrait clips are fitted with black bars instead of stretched.
- Dragging a cut's Camera point moves its transition with it.
- A new switching pass also replaces a cut in the half second before its first switch.
- The arrow keys no longer move the focus outline in the Multicam window.

## 1.1.5 (November 21, 2026)

- The panel's frame pad and controls follow keyframes: a keyframed region or point no longer jumps, and shows the keyframed value at the edit cursor (the play position while playing). *Keyframe all* keys the values the keyframes give at the edit cursor.

## 1.1.4 (November 21, 2026)

- Pan & Zoom and Zoom to Region move smoothly on photos and screenshots; the slow zoom no longer jitters on still pictures.

## 1.1.3 (November 20, 2026)

- If ReaImGui is missing, the panel and the Multicam window offer to open ReaPack on it.
- Clearer install steps, clearer wording for line-up results, and a picture of the Multicam window in the manual.

## 1.1.2 (November 20, 2026)

- Multicam: line the cameras up by their audio, with a setup option that's on by default. Clips move to where their sound matches camera 1 or any reference track, to within a millisecond, in one undo step. Clips that don't match stay put and are listed. Scripts can use `LS.multicam_sync`.

## 1.1.1 (November 20, 2026)

- The repository moved to [github.com/larryseyer/larry-seyer-video-effects](https://github.com/larryseyer/larry-seyer-video-effects). The old address still works.

## 1.1.0 (November 20, 2026)

- The multicam switcher: cut between camera tracks while the project plays with the number keys, the Multicam window or a click on a camera in the Video window. Each switch can be a cut or one of 11 transitions. New actions: *Larry Seyer Video Effects - Multicam*, and *Multicam camera 1* to *9* plus Shift versions. This brought the pack to 43 effects.

## 1.0.4 (November 20, 2026)

- The pan-and-zoom effect was renamed **Pan & Zoom**. Projects that use the old name keep working.

## 1.0.3 (November 20, 2026)

- Effect descriptions and documentation no longer name other products.

## 1.0.2 (November 20, 2026)

- Works with either Track order setting (top or bottom track in front); the panel's **+** buttons put new title tracks in front.
- Fixed installing presets on a REAPER that had never saved a preset.

## 1.0.1 (November 20, 2026)

- Lower thirds, titles, credits and callouts no longer black out the video in projects whose video settings stretch items to the project size.

## 1.0.0 (November 20, 2026)

- First release: 40 Video Processor effects with the control panel, the manual and the AI reference.
