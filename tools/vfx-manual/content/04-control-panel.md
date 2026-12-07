---
title: "The control panel"
description: "A tour of the panel: header buttons, Lock, the effect library and search, the effect list, and every kind of control."
slug: 04-control-panel
---

# 4. The control panel

The control panel is where I spend most of my time. Open it from *Actions > Show action list* by running **Larry Seyer Video Effects**. It remembers its position and size, and reopens where you left it.

![A vineyard shot as a tilted card with a border and drop shadow over a cloudy sky; the panel shows position, scale and rotation controls](images/transform-transform.webp)
*The panel with Transform selected: the library on the left, the effect list and controls on the right*

The panel always works on **what you have selected**:

- With an **item** selected, it shows and edits that item's effects (just that clip).
- With no item but a **track** selected, it shows and edits that track's effects (everything on the track).
- With nothing selected, it says *Select a track or an item to add and edit video effects.*

## The header

The top row has these buttons:

| Button | What it does |
|---|---|
| **+ Lower third** | Adds a lower third item with the text `Your Name \| Subtitle`. |
| **+ Title** | Adds a title card item with the text `Title \| Subtitle`. |
| **+ Callout** | Adds a callout item with the text `Label`. |
| **Multicam** | Opens the Multicam window ([chapter 13](13-multicam.md)). |
| **Help** | Opens the manual in your web browser. |

The three **+** buttons all work the same way. Each one makes a transparent title item **5 seconds** long at the edit cursor, or over the time selection if you've made one, with half-second fades (shorter on a very short item) that time the animation. The item goes on a track named **Titles**: the first Titles track that has nothing at that time. Only when every Titles track is busy there does the panel add a new one, in front of everything. The new item is selected, so the panel shows it right away and you can type the text.

## Lock

The second row has a **Lock** checkbox and the name of what the panel is editing, like *Item: interview.mp4* or *Track 3: Titles*. Long names are shortened with "..." and show in full when you hover over them.

Tick **Lock** to keep the panel on the current item or track while you select other things. That's handy when you want to keep adjusting a title while clicking around the timeline. While Lock is on, the line reads *Locked to ...* in color. Untick it to follow the selection again. The **+** buttons turn Lock off, so the panel moves to the new item.

## The library

The left side is the **library**: every effect, in groups (Transform, Color, Look, Transition, Title, Tutorial, Compose and Time).

- **Click an effect to add it** to the selected item or track. Its controls appear on the right.
- **Hover over an effect** to see what it does and where it goes.
- **Click a group header** to open or close that group. Each project tab remembers which groups you had open; a new project starts with Transform open.
- **Search effects** at the top filters the list. It matches effect names, group names, descriptions and extra keywords, so *transition* finds all the transitions and *handheld* finds Camera Shake. While you search, every group with a match opens.

If you pick an effect that only works on a track while an item is selected, the panel adds it to that item's track, switches to the track and tells you in a colored note. Click an item to go back to editing its own effects. If you pick a title or callout with no item selected, the panel makes a title item for it, just like the **+** buttons.

## The effect list

At the top of the right side is the list of effects on the item or track, in the order they run (top first). Each line has:

- a **checkbox** to switch the effect on or off without removing it,
- its **name** (click to show its controls),
- **Up** and **Down** to change the order, and
- **X** to remove it.

Other Video Processors or plug-ins on the same item or track are listed too, marked *(not an LS effect)*. The panel doesn't edit those; open them with their own window.

Every change you make in the panel is a normal REAPER undo step.

## The effect header

Under the list, the selected effect shows its name and a short description, then a row of buttons:

| Button | What it does |
|---|---|
| **< Key** | Moves the edit cursor to the previous keyframe of any control in this effect. |
| **Keyframe all** | Adds a keyframe for every control at the edit cursor. |
| **Key >** | Moves the edit cursor to the next keyframe. |
| **Reset** | Puts every control back to its default. |
| **FX window** | Opens the effect in REAPER's own Video Processor window. |

For title and callout effects on an item, there's also a **text box** that edits the item name, which is the text on screen. Use `|` to start a new line. While playback is stopped, the Video window updates about a third of a second after you stop typing.

## Controls

Every control has a tooltip; hover over it to see what it does. **Double-click a control to reset it to its default.** The controls come in a few kinds.

### Sliders, menus and checkboxes

Most controls are sliders: drag them left or right. Menus choose between named options, and checkboxes switch something on or off. Related colors are combined into a single **color picker**: click the swatch to choose a color.

### Color wheels

![Close-up of the panel's four color wheels for lift, gamma, gain and offset, with exposure, contrast, saturation and temperature sliders below](images/color-feature-color-wheels.webp)
*Color wheels: drag lift, gamma, gain and offset right in the panel*

Color Grade shows lift, gamma, gain and offset as **wheels**. Drag the dot toward a color to push the shadows, midtones, highlights or everything toward it. **Hold Shift** for finer moves, and **double-click** a wheel to center it again. The slider under each wheel is its master control.

### Curve editors

![Close-up of the panel's curve editors: an S-shaped master curve with red, green and blue tabs, and a hue-vs-hue curve over a rainbow strip](images/color-feature-curve-editors.webp)
*Curve editors: RGB curves and hue curves you drag in the panel*

Curves shows a curve editor with **Master, Red, Green and Blue** tabs and seven points per curve. Hue Curves has its own editor with **Hue vs Hue shift**, **Hue vs Saturation** and **Hue vs Brightness** tabs and six points per curve. Drag a point up or down, and double-click a point to reset it.

### The frame pad

![Close-up of the panel's frame pad with a mint spotlight area and its corner resize handle, above the area sliders](images/tutorial-feature-drag-frame.webp)
*The frame pad: move points and resize regions right on the panel*

Effects with a position or an area show a **frame pad**: a small 16:9 picture of the frame. Drag points to move them. Drag a region to move it, and drag its corner square to resize it. Watch the result in REAPER's Video window as you go. Effects with a frame pad include Border & Shadow, Callout, Corner Pin, Blur or Pixelate Region, Magnifier, Multiview Camera Select, Pan & Zoom, Reframe & Letterbox, Shape Wipe, Spotlight, Transform, Vignette, Zoom & Motion Blur and Zoom to Region.

### The keyframe diamond

![Close-up of the Transform controls with filled mint key diamonds on Position X, Scale and Rotation, and the Key, Keyframe all and Reset buttons above](images/transform-feature-keyframes.webp)
*Keyframes: one click keys any control, with buttons to step between keys*

Beside every control is a small **diamond**:

- **Hollow:** the control has no keyframes.
- **Filled:** the control has keyframes.
- **Colored:** there's a keyframe right at the edit cursor.

Click the diamond to add a keyframe at the edit cursor, or click it again to remove that keyframe. [Keyframes and automation](14-keyframes.md) has the details.

## Working without the panel

You never have to use the panel. Add a **Video processor** to any item or track, open its preset list and choose an **LS** entry. The panel will recognize it later, and REAPER's own window (the **FX window** button) shows the same controls as plain sliders.
