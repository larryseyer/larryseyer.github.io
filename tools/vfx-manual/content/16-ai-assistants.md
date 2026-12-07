---
title: "Using it with AI assistants"
description: "The AI reference, the scripting API that takes control names, and the ready-made skill folder."
slug: 16-ai-assistants
---

# 16. Using it with AI assistants

The pack is ready for AI assistants. If you work with one that can drive REAPER through scripts, it comes with everything the assistant needs to use every effect correctly.

## The AI reference

`Video/docs/AI-REFERENCE.md` in the repository is a complete reference written for AI assistants. It's generated from the same effect files as this manual, so it always matches the code. It covers:

- how to check that the presets are installed and find the pack's folder,
- the scripting API (below),
- the rules that aren't obvious (items and tracks, one item at a time per track, layers, text from item names, fades driving animation, transitions on crossfades, keyframes, effect order),
- recipes for tutorial videos and for multicam editing, and
- every effect with its preset name, placement, controls, ranges and working examples.

Point your assistant at that file and ask it to build or change your video.

## The scripting API

`Video/lib/agent.lua` is a small ReaScript Lua API that lets a script use **control names instead of numbers**, with real values instead of 0 to 1. Every call checks names and ranges and stops with a clear message listing the valid choices.

A script loads it like this (the pack's folder is saved in REAPER the first time the panel or the install action runs):

```lua
local LS = dofile(reaper.GetExtState("LS_VIDEO_FX", "path") .. "lib/agent.lua")
LS.ensure_presets()
local fx = LS.add_to_item(item, "LS Color: Color Grade", { temp = 0.25, sat = 1.1 })
```

| Function | What it does |
|---|---|
| `LS.ensure_presets()` | Installs or updates the presets in this REAPER if needed. |
| `LS.effects()`, `LS.effect(name)`, `LS.controls(name)` | List the effects, find one by preset name or title, and list its controls. |
| `LS.add_to_item(item, name, params)` | Adds an effect to one clip. |
| `LS.add_to_track(track, name, params)` | Adds an effect to a track. |
| `LS.set(obj, fx, params)` | Changes controls on an effect that's already there. |
| `LS.keyframe(obj, fx, var, time, value)` | Writes a keyframe: the control reaches the value at that project time. |
| `LS.add_title(track, pos, len, text, name, params, fade_in, fade_out)` | Makes a transparent title item with that text and adds a title, lower third, credits or callout effect. |
| `LS.add_track(name, index)`, `LS.add_track_in_front_of(track, name)`, `LS.front_is_top()` | Add tracks on the correct side for either Track order setting. |
| `LS.add_media(track, path, pos, len, offset)` | Puts a media file on a track (a still picture holds for the whole item). |
| `LS.crossfade(item_a, item_b)` | Turns an overlap into a crossfade, so a transition on the track plays there. |
| `LS.multicam_setup(tracks)` | Sets up a multicam from 2 to 9 camera tracks. |
| `LS.multicam_sync(multicam_track, reference_track)` | Lines the cameras up by their audio, in one undo step. |
| `LS.multicam_cut(multicam_track, time, cam, transition, frames, dir)` | Switches to a camera at a time, with a cut or a transition. |

## The skill folder

The pack also includes a ready-made skill folder for AI assistants that support skills. It's in the pack's `ai` folder (in the repository, under `Video/ai/`), and ReaPack installs it with everything else. It holds a short set of instructions and a copy of the reference. Copy it into your assistant's skills folder and the assistant knows how to use every effect when you ask it to build or edit a video in REAPER. Check your assistant's own documentation for where skills go.

## Things worth telling your assistant

- Run the panel once in REAPER first, so the presets are installed and the pack's folder is known.
- Turn off the preview-only switches before rendering (see [Performance and rendering](15-performance-and-rendering.md)).
- Render a short section and look at it before rendering the whole video.
