---
title: "Keyframes and automation"
description: "Keyframe any control from the panel, step between keys, and edit keyframes as ordinary REAPER envelopes."
slug: 14-keyframes
---

# 14. Keyframes and automation

Any control on any effect can change over time. In the panel that takes one click, and underneath it's plain REAPER automation, so you can edit it however you like.

![Close-up of the Transform controls with filled mint key diamonds on Position X, Scale and Rotation, and the Key, Keyframe all and Reset buttons above](images/transform-feature-keyframes.webp)
*Keyframes: one click keys any control, with buttons to step between keys*

## Keyframing in the panel

1. Put the **edit cursor** where you want the change to happen.
2. Set the control to the value you want there.
3. Click the **diamond** beside the control. That's a keyframe.
4. Move the edit cursor, change the control again, and click the diamond again (or, once the control already has keyframes, just change the value: see below).

The diamond tells you where you are:

- **Hollow:** no keyframes on this control.
- **Filled:** this control has keyframes somewhere.
- **Colored:** there's a keyframe right at the edit cursor. Click it to remove that keyframe.

**Once a control has keyframes, changing it keys the new value at the edit cursor.** You don't have to click the diamond each time; just move the cursor and adjust.

The buttons above the controls help too:

- **< Key** and **Key >** move the edit cursor to the previous or next keyframe of any control in this effect.
- **Keyframe all** keys every control in the effect at the edit cursor, with the values they have there. That's a good way to lock in a starting point before you animate.

During playback, keyed controls in the panel show their values at the play position.

## What a keyframe really is

Keyframes are ordinary REAPER **FX envelopes** on the Video Processor, holding the control's real value, with linear points.

- On an **item**, they're take envelopes, so they move with the item when you move it.
- On a **track**, they're track envelopes, tied to project time.

You can show them in the arrange view and drag, copy or delete points there like any other automation. An effect's own easing (for example, the Smoothness setting on a transition or the Easing setting on Zoom to Region) still shapes the motion between your points.

## Common uses

- **Zoom in on a moment** with Zoom to Region or Transform: key the normal framing, move ahead, key the zoomed framing.
- **Make a Glitch or Camera Shake hit on a beat:** key the amount at zero, then up for a few frames, then back to zero.
- **Freeze on an exact frame:** key Freeze & Stutter's Freeze on at that frame. Switching it on by hand during playback lands about a second late, because REAPER has already prepared the next frames.
- **Drive an effect yourself instead of with the fades:** set **Animate with** to **Manual** and keyframe **Manual amount** from 0 to 1. A straight ramp is enough; the effect adds its own easing.
- **Drive a transition by hand:** set the transition's **Source** to **Manual** and keyframe **Manual progress** from 0 to 1.

## Changes during playback

Changing a control while the project plays shows up about a second later, because REAPER prepares video frames ahead of the play position. Keyframes take effect on their exact frame. When timing matters, use keyframes.
