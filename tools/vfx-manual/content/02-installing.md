---
title: "Installing and updating"
description: "Install with ReaPack, add ReaImGui, run the panel once to add the 43 presets, and keep it up to date."
slug: 02-installing
---

# 2. Installing and updating

I install everything through ReaPack, so updates arrive the same way. It takes four steps, and the last one matters more than it looks.

## Install

1. **Install ReaPack** if you don't have it yet ([reapack.com](https://reapack.com)).
2. In REAPER, choose *Extensions > ReaPack > Import repositories* and paste this address:

   ```
   https://raw.githubusercontent.com/larryseyer/larry-seyer-video-effects/main/index.xml
   ```

   Importing the repository doesn't install anything by itself. It just tells ReaPack where to look.
3. Choose *Extensions > ReaPack > Browse packages*, type **Larry Seyer** in the filter, right-click **Larry Seyer Video Effects** and choose *Install*. If you don't have **ReaImGui**, type *ReaImGui* in the same window and install that too. Click *Apply*, and restart REAPER if ReaPack asks you to.
4. **Run it once.** Open *Actions > Show action list*, search for **Larry Seyer Video Effects** and run it. The control panel opens and adds the **43 LS presets** to the Video Processor preset list.

That last step is the one people miss. ReaPack copies the files, but it can't add presets to REAPER by itself. Until you run the panel once, the LS presets aren't in the Video Processor list.

If ReaImGui isn't installed when you run the panel, a message says the pack needs it and offers to open ReaPack on ReaImGui. Install it, click *Apply*, restart REAPER and run the panel again.

## What gets installed

After installing, the Actions list has these entries:

| Action | What it does |
|---|---|
| Larry Seyer Video Effects | Opens the control panel (and installs or updates the presets if needed). |
| Larry Seyer Video Effects - Multicam | Opens the Multicam window (and installs or updates the presets if needed). |
| Larry Seyer Video Effects - Install or update presets | Adds or refreshes the LS presets without opening anything, then tells you how many it installed. |
| Larry Seyer Video Effects - Multicam camera 1 to 9 | Switches the multicam to that camera. Meant for the number keys (see [The multicam switcher](13-multicam.md)). |
| Larry Seyer Video Effects - Multicam camera 1 to 9 (Shift) | The same, but switches the other way: a cut instead of the transition, or the transition instead of a cut. |

## Your own presets are safe

The presets live in REAPER's Video Processor preset file. When the pack installs, it only touches presets whose names start with **LS** and a group name (like `LS Color: ...`). Everything else in that file, including your own video presets, is kept exactly as it was. The very first install also saves a backup copy of the preset file next to it, named `builtin_video_processor.before-LS-Video-FX.ini`.

Some effects have been renamed over time. Projects that use an old preset name still find the effect.

## Fonts

The title and callout effects have Font menus that name styles (Clean sans, Serif, Mono and so on). When the panel installs the presets, it picks a font for each style that comes with your computer's operating system, so titles look right without installing any fonts.

## Updating

Choose *Extensions > ReaPack > Synchronize packages*. The next time you open the control panel or the Multicam window, it brings the presets up to date on its own. You can also run *Larry Seyer Video Effects - Install or update presets* from the Actions list.

## Removing it

Uninstall **Larry Seyer Video Effects** in ReaPack's package browser. That removes the panel, the Multicam window and the actions. The pack doesn't remove the LS entries from the Video Processor preset list, so projects that use them keep rendering.
