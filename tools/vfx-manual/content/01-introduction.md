---
title: "Introduction and requirements"
description: "What Larry Seyer Video Effects is, what you need to run it, and how this guide is laid out."
slug: 01-introduction
---

# 1. Introduction and requirements

![A river at sunset with a before/after split line: the left half untouched, the right half warmer; the panel shows four color wheels and primary controls](images/color-color-grade.webp)
*Color Grade: lift, gamma, gain and offset wheels with a before/after split*

REAPER is my video editor as well as my DAW. It cuts, crossfades and renders video very well, but its own video effects stop at the basics. For every show and every tutorial I was either building graphics in another program or doing without.

Larry Seyer Video Effects is the toolkit I made so the whole video gets finished in REAPER. It's **43 video effects** for REAPER's Video Processor, plus a **control panel** to drive them and a **multicam switcher** for cutting between cameras. It's free, and it's open source under the MIT license.

Here's what's in the box:

- **Color:** lift, gamma, gain and offset wheels, curves, hue curves, isolating one color, one-menu looks and vignettes.
- **Titles:** lower thirds, title cards and rolling credits that take their text from the item name and animate over the item's fades.
- **A tutorial toolkit:** callouts with a box, an arrow and a label, zoom to region, spotlight, a magnifier, and blur or pixelate for anything private on screen.
- **Transitions on crossfades:** put one on a track and every crossfade on it becomes a dissolve, push, zoom, shape wipe, flash or light leak.
- **Placement and framing:** picture-in-picture and logos, pan and zoom, corner pin, borders and drop shadows, and reframing for vertical video.
- **Looks:** film, old TV, glow, glitch, sharpening, echo trails, a pulse in time with the music, and motion blur.
- **Compose and time:** green screen keying, blend modes, split screens, freeze frames and stutter.
- **A multicam switcher:** cut between up to nine cameras while the project plays, lined up for you by their sound.

## The one idea that makes it work

Every effect is an **ordinary REAPER Video Processor preset**, named like `LS Color: Color Grade`. The control panel is just a comfortable way to add and adjust them. That means a project renders exactly the same on any computer that has the presets installed, whether the panel is open or not, and you can always reach an effect without the panel by adding a Video Processor and picking an **LS** entry from its preset list. [How the pack works](03-how-it-works.md) explains this in more detail.

## What you need

- **REAPER**, with its built-in Video Processor. The effects run inside it, so nothing else is needed to play or render a project that uses them.
- **ReaPack**, the free package manager for REAPER, to install the pack and get updates.
- **ReaImGui**, a free REAPER extension (installed through ReaPack). The control panel and the Multicam window are built with it. If it's missing, the panel tells you and offers to open ReaPack on it.

The effects themselves don't need ReaImGui. Only the panel and the Multicam window do.

## How to use this guide

The chapters follow the order you'll probably need them:

- **Chapters 1 to 4** get you installed and comfortable: how the pack works and a tour of the control panel.
- **Chapters 5 to 12** cover every effect, group by group, in the same order as the panel's library. Each effect has a picture, what it does, where it goes (an item, a track or either), its preset name, a table of every control with its range and default, a few settings to try, and tips.
- **Chapter 13** is the multicam switcher in depth.
- **Chapters 14 to 16** cover keyframes, performance and rendering, and using the pack with an AI assistant.
- **Chapters 17 to 20** are troubleshooting, known limitations, the version history, and the license and links.

Use the search box to jump straight to an effect or a control. Everything in this guide describes version **1.1.8**.

A few words I use throughout:

- An **item** is one clip on the timeline. An effect on an item changes only that clip.
- A **track** effect changes everything on the track. Some effects (transitions, Split Screen, the Multicam effects) only work on a track.
- The **Video window** is REAPER's video preview (*View > Video*).
- **In front** means the track whose picture covers the others. *Project Settings > Video > Track order* decides whether that's the top or the bottom track.
