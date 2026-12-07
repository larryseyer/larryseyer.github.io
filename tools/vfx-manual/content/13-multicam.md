---
title: "The multicam switcher"
description: "Set up a multicam from camera tracks, line the cameras up by their sound, cut while it plays, and edit cuts and transitions."
slug: 13-multicam
---

# 13. The multicam switcher

When I film a performance with several cameras, I want to cut it the way a live switcher does: play it, and press the number of the camera I want. That's what the Multicam window does. It works with **2 to 9 cameras**, each on its own track.

![The Multicam window with numbered camera buttons and transition settings for the next cut](images/transform-feature-multicam-window.webp)
*The Multicam window: camera buttons and per-cut transitions in one place*

## Setting up

1. **Put each camera on its own track.** Name the tracks after the cameras (Wide, Keys, Guitar...). Those names show up in the window and in the Video window.
2. **Open the Multicam window.** Click **Multicam** in the control panel, or run *Larry Seyer Video Effects - Multicam* from the Actions list.
3. **Select the camera tracks** (2 to 9). From top to bottom they become cameras 1, 2, 3 and so on.
4. Leave **Line them up by their audio** ticked if the cameras weren't started at the same moment (it's on by default; more on this below). If you've already lined them up yourself, untick it.
5. Click **Set up from selected tracks**.

The window then:

- adds a track named **Multicam** with the **Multicam Switcher** effect, in front of the camera tracks,
- adds a **Multicam Camera** effect to each camera track, with its number, and
- if lining up by audio is ticked, starts lining the cameras up.

If fewer than two or more than nine tracks are selected, it says *Select your camera tracks first (2 to 9 tracks).* Setup is one undo step.

## Switcher view and program view

![Switcher view: the program picture above four camera thumbnails, with the Multicam Switcher controls in the panel](images/transform-multicam-switcher.webp)
*Switcher view: the program on top, every camera underneath, the live camera outlined in red*

While the Multicam window is open, the Video window shows **switcher view**: the program (your edit) large, with every camera underneath it, labeled with its track name, and the camera that's on air **outlined in red**. The radio buttons at the top of the window switch between **Switcher view** and **Program view**.

Close the window and the Video window goes back to **program view**, which is what renders. You don't have to remember to switch it back.

## Cutting while it plays

Press play (**Space** works while the window has focus), then switch cameras any of these ways:

- press **1 to 9** on the keyboard (the number row or the keypad),
- click a **camera button** in the Multicam window, or
- **click a camera** in the Video window's switcher view.

Each switch is a cut at that moment. If you don't like a section, play it again and switch again: your new pass replaces the earlier cuts from your first switch to your last, plus any cut in the half second before your first switch.

![The Multicam window with camera buttons and transition settings, beside a switcher view of four cameras with the program picture on top](images/transform-multicam-clicks.webp)
*Clicking a camera in the Video window cuts to it*

Clicking in the Video window is handled by the **Multicam Clicks** effect, which the window adds to REAPER's Monitoring FX while it's open and removes when you close it. It's never part of a render.

## Fixing cuts while stopped

With playback stopped:

- a **number** (or a click on a camera) changes the camera of the shot at the edit cursor,
- **Left** and **Right arrows**, or **< Previous** and **Next >**, jump between cuts,
- **Delete** (or Backspace), or **Remove cut**, removes the cut at the cursor.

Under the cut buttons the window tells you what's at the cursor, for example *At the cursor: camera 1 from 1.1.00 (cut).*

## Cuts or transitions

The **Switch with** section sets how a switch happens:

- **Cut** (the default), or
- **Transition**, with a choice of **Cross dissolve** (the default choice), **Dip to black**, **Dip to white**, **Additive dissolve**, **Blur dissolve**, **Luma dissolve**, **Push**, **Slide in**, **Slide out**, **Split open** or **Squeeze**.

Set the transition's length with **frames** (1 to 120, default 12). Push, the two Slides, Split open and Squeeze also have a **direction** (Left, Right, Up or Down). The window remembers these settings between sessions.

**Hold Shift** while you switch to get the other one for that single switch: a cut when you're set to a transition, or the transition when you're set to Cut.

To change a cut that's already there, put the edit cursor on it and click **Give it the transition** (it gets the transition currently chosen) or **Make it a cut**.

Transitions play and render in order. If you jump the play cursor into the middle of one, it shows as a straight cut, which is expected.

## How cuts are stored

The cuts are points on the Multicam Switcher's **Camera** envelope on the Multicam track. So you can also see, drag, copy or delete them in the arrange view like any envelope point.

Each point carries its cut's transition in its value, just above the camera number. For example, 2.0288 means camera 2 with a 15-frame cross dissolve. Because of that, the transition always travels with its cut when you drag or copy it. To change a cut's camera or transition, use the Multicam window. If you type a whole number into a point by hand, that cut uses the switcher's own **Transition**, **Transition frames** and **Direction** controls instead.

Projects cut with a version before 1.1.7 kept transitions on separate envelopes. They're converted when the Multicam window opens. Check the transitions after converting, because some can come back as straight cuts (see [Known limitations](18-known-limitations.md)).

## Number keys anywhere in REAPER

The number keys work while the Multicam window has focus. After you click in the Video window, the focus is there instead. To switch from the keyboard no matter which window has focus, give the camera actions shortcuts:

1. Open *Actions > Show action list*.
2. Find *Larry Seyer Video Effects - Multicam camera 1*, select it and click *Add* to assign the **1** key.
3. Do the same for cameras 2 to 9, and assign the *(Shift)* versions to Shift+1 to Shift+9.

While playing, these actions cut to that camera at the play position. While stopped, they change the shot at the edit cursor. If the project has no Multicam Switcher, they say so.

## Lining cameras up by audio

![The Multicam window after lining up four cameras by their audio: camera buttons, Switch with settings, cut tools and the Line up by audio results listing how far each clip moved](images/multicam-window-line-up.jpg)
*Line up by audio: each clip moves to where its sound matches the reference*

Cameras are rarely started at the same moment. If each camera recorded the sound of the performance (its own microphone, or a feed from the desk), the Multicam window can line them up for you. Setup does it automatically when **Line them up by their audio** is ticked. To do it later:

1. Open the **Line up by audio** section.
2. Choose the **reference**: camera 1 by default, or any other track with clips, such as a board mix.
3. Click **Line up the cameras**. A progress bar shows *Listening...* while it works.

Every clip on every camera track moves to where its sound matches the reference, to within a millisecond, and the window lists what moved. **Undo** puts everything back in one step.

- A camera that was stopped and started again (several clips on its track) is fine: each clip is lined up on its own.
- A clip that belongs before the start of the project is trimmed at its start instead.
- Clips whose sound doesn't match (a silent camera, a different song) stay where they are, and the list says so. A clip needs about **five seconds** of sound in common with the reference.
- Cameras' clocks run at slightly different speeds. When a clip drifts more than **10 ms** against the reference over its length, it's lined up at its middle and the list says how far it drifts.
- Lining up only moves clips. It doesn't change the video or the sound.

## Good to know

- **Color matching:** put color effects on a camera track **before** its Multicam Camera effect. The Multicam Camera effect must stay last, and the Multicam window moves it back to last when it opens.
- **Portrait clips** (a phone held upright) show with black bars at the sides, the same way REAPER shows them on their own.
- **A camera that starts late or stops early** shows black where its track has no video, and *no video* in switcher view.
- **Camera audio** plays as usual. Mute or lower the camera tracks if your mix is on other tracks.
- **One multiview recording** (four or nine cameras recorded into one picture): put it on the track behind the switcher and set the switcher's **Source** to **2x2 multiview** or **3x3 multiview**. **Edge trim** hides the dividers between cells. Multiview Camera Select is the item-by-item alternative ([chapter 5](05-transform.md#multiview-camera-select)).

The Multicam Switcher's full list of controls is in [chapter 5](05-transform.md#multicam-switcher).
