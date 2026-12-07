---
title: "Transform: placing, framing and moving the picture"
description: "Borders, picture-in-picture, pan and zoom, corner pin, reframing, camera shake and the multicam effects."
slug: 05-transform
---

# 5. Transform: placing, framing and moving the picture

These are the effects I reach for to put a picture where I want it. Most of them can go on a single item or on a whole track. The ones that shrink or frame a picture (Border & Shadow, Picture-in-Picture & Logo, Transform) show the tracks behind them in the space around it, so put the foreground clip on a track in front of the background. Which track counts as "in front" is set in *Project Settings > Video > Track order* (see [How the pack works](03-how-it-works.md)).

Effects with a position or an area get a **frame pad** in the panel: a small 16:9 picture you drag points and regions around on. Border & Shadow, Corner Pin, Multiview Camera Select, Pan & Zoom, Reframe & Letterbox, Transform and Zoom to Region all have one.

The three Multicam effects (Multicam Camera, Multicam Clicks and Multicam Switcher) are set up for you by the Multicam window. They're listed here so every effect is in one place, but the full story is in [The multicam switcher](13-multicam.md).

**In this chapter:** [Border & Shadow](#border-shadow), [Camera Shake](#camera-shake), [Corner Pin](#corner-pin), [Flip & Mirror](#flip-mirror), [Multicam Camera](#multicam-camera), [Multicam Clicks](#multicam-clicks), [Multicam Switcher](#multicam-switcher), [Multiview Camera Select](#multiview-camera-select), [Pan & Zoom](#pan-zoom), [Picture-in-Picture & Logo](#picture-in-picture-logo), [Reframe & Letterbox](#reframe-letterbox), [Transform](#transform), [Zoom to Region](#zoom-to-region)

## Border & Shadow

![A river scene inset over a cloudy sky with a teal-to-white gradient border, rounded corners and a drop shadow; the panel shows the Border & Shadow controls](images/transform-border-shadow.webp)
*Border & Shadow: a gradient border, rounded corners and a soft drop shadow*

Frames a clip with a border (solid, double, glow or gradient), rounded corners, a drop shadow and soft inner shading, over the tracks behind it, a blurred copy or a color.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Border & Shadow`.

| Control | What it does | Range (default) |
|---|---|---|
| Picture size | 1 makes picture plus border fill the frame; smaller insets it. | 0.1 to 1 (0.85) |
| Position X | Offset, -1 left to 1 right (half-frame units). | -1 to 1 (0) |
| Position Y | Offset, -1 up to 1 down. | -1 to 1 (0) |
| Corner radius | Corner rounding, fraction of the shorter side. | 0 to 0.5 (0.03) |
| Border style | Border look. | None, Solid, Double line, Glow, Gradient (default: Solid) |
| Border width | Border width, fraction of frame height (glow spreads three times wider). | 0 to 0.06 (0.008) |
| Border color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Second border color | Color picker: click the swatch to choose the color. | any color (default #3DDEA8) |
| Border opacity | Border opacity. | 0 to 1 (1) |
| Shadow opacity | Drop shadow strength. | 0 to 1 (0.6) |
| Shadow distance | Shadow offset, fraction of frame height. | 0 to 0.1 (0.015) |
| Shadow angle | Direction the shadow falls in degrees (90 = down). | -180 to 180 (120) |
| Shadow softness | Shadow blur, fraction of frame height. | 0 to 0.15 (0.03) |
| Shadow color | Color picker: click the swatch to choose the color. | any color (default #000000) |
| Inner shading | Darkens the picture toward its edges. | 0 to 1 (0.25) |
| Shading size | How far the inner shading reaches. | 0.005 to 0.3 (0.06) |
| Background | What shows around the framed picture. | Tracks behind, Blurred copy, Solid color, Black (default: Tracks behind) |
| Background color | Color picker: click the swatch to choose the color. | any color (default #1A1A1F) |

**Try this:**

- *Framed clip over blurred background*: Picture size 0.85, Border style Solid, Border width 0.008, Corner radius 0.03, Background Blurred copy, Shadow opacity 0.6.
- *Mint glow frame*: Picture size 1, Border style Glow, Border width 0.008, Border red 0.24, Border green 0.87, Border blue 0.66.

## Camera Shake

![An autumn road shot tilted and shifted by the Camera Shake effect, with the panel showing amount, rotation, speed and style](images/transform-camera-shake.webp)
*Camera Shake: handheld drift, jitter or an earthquake rumble*

Handheld drift, nervous jitter or an earthquake rumble. Automate the amount to hit specific moments.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Camera Shake`.

It's in Transform, but searching the library for *motion*, *look*, *handheld* or *wobble* finds it too.

| Control | What it does | Range (default) |
|---|---|---|
| Amount | Movement in frame widths (0.015 gentle, 0.05 violent). | 0 to 0.1 (0.015) |
| Rotation (deg) | Rotation wobble in degrees. | 0 to 10 (1) |
| Speed | Wobbles per second. | 0.05 to 20 (1.5) |
| Style | Smooth handheld drift, nervous jitter, or a mix (earthquake). | Handheld, Jitter, Earthquake (default: Handheld) |
| Seed | Changes the random pattern. | 0 to 100 (1) |
| Zoom to hide edges | Zooms in slightly so moving edges stay hidden. | off/on (on) |

**Try this:**

- *Handheld feel*: Amount 0.01, Rotation (deg) 0.6, Speed 1, Style Handheld.
- *Impact hit*: Style Earthquake, Amount 0.04. Keyframe Amount from 0.04 down to 0 over half a second.

## Corner Pin

![A river clip pinned in perspective over a cloudy sky; the panel shows a frame pad with four draggable corner points](images/transform-corner-pin.webp)
*Corner Pin: drag the four corners on the panel's frame pad*

Pins the four corners of this clip anywhere on screen, for putting a screen recording onto a monitor or a sign in the shot.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Corner Pin`.

Drag the four corner points on the panel's frame pad until they sit on the corners of the screen or sign in your shot.

| Control | What it does | Range (default) |
|---|---|---|
| Top left X | Corner positions are fractions of the frame (0..1, may go off screen). | -0.5 to 1.5 (0.15) |
| Top left Y | Same as the row above. | -0.5 to 1.5 (0.15) |
| Top right X | Same as the row above. | -0.5 to 1.5 (0.85) |
| Top right Y | Same as the row above. | -0.5 to 1.5 (0.1) |
| Bottom right X | Same as the row above. | -0.5 to 1.5 (0.8) |
| Bottom right Y | Same as the row above. | -0.5 to 1.5 (0.9) |
| Bottom left X | Same as the row above. | -0.5 to 1.5 (0.2) |
| Bottom left Y | Same as the row above. | -0.5 to 1.5 (0.85) |
| Opacity | 0 invisible, 1 solid. | 0 to 1 (1) |

**Try this:**

- *Screen recording on a monitor in the shot*: Top left X 0.31, Top left Y 0.22, Top right X 0.62, Top right Y 0.2, Bottom right X 0.63, Bottom right Y 0.55, Bottom left X 0.3, Bottom left Y 0.56. Put on the screen recording item, on a track in front of the camera shot; move the four corners onto the monitor.

**Tips:**

- Drag the four corner points on the panel's frame pad.

## Flip & Mirror

![Sunflowers turned into a four-way kaleidoscope, with the Flip & Mirror mode menu in the panel](images/transform-flip-mirror.webp)
*Flip & Mirror: flips, mirrored halves and a four-way kaleidoscope*

Flips the picture or mirrors one half onto the other, including a four-way kaleidoscope.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Flip & Mirror`.

| Control | What it does | Range (default) |
|---|---|---|
| Mode | What to flip or mirror. | Off, Flip horizontal, Flip vertical, Rotate 180, Mirror left half, Mirror right half, Mirror top half, Mirror bottom half, Kaleidoscope (default: Flip horizontal) |
| Mirror line | Moves the mirror line away from the center, -0.5..0.5. | -0.5 to 0.5 (0) |

**Try this:**

- *Kaleidoscope*: Mode Kaleidoscope.

## Multicam Camera

![The panel showing the Multicam Camera number on camera track 2, with camera 2's sunflower field in the video window and the switcher view below it](images/transform-multicam-camera.webp)
*Multicam Camera: marks each camera track with its number*

Marks a track as a camera for the Multicam Switcher and gives it its number. The Multicam action adds it to each camera track; keep it last in the track's effects (put color matching before it).

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transform: Multicam Camera`.

You normally don't add this yourself. The Multicam window puts one on each camera track during setup. It must stay **last** on the camera track, so put any color matching before it (the Multicam window moves it back to last when it opens). More in [The multicam switcher](13-multicam.md).

| Control | What it does | Range (default) |
|---|---|---|
| Camera number | This track's camera number in the Multicam Switcher (1-9). | 1 to 9 (1) |

**Try this:**

- *Camera 2*: Camera number 2.

## Multicam Clicks

![The Multicam window with camera buttons and transition settings, beside a switcher view of four cameras with the program picture on top](images/transform-multicam-clicks.webp)
*Multicam Clicks: click a camera in the video window to cut to it*

Lets you click a camera in the video window to cut to it while the Multicam Switcher shows switcher view. Lives in Monitoring FX (never in renders); the Larry Seyer Video Effects - Multicam action adds it while open and removes it when closed.

**Goes on:** REAPER's Monitoring FX, added and removed by the Multicam window. It never renders. Preset name: `LS Transform: Multicam Clicks`.

This one isn't in the panel's library. It lives in REAPER's Monitoring FX, so it never ends up in a render. The Multicam window adds it while the window is open and removes it when you close the window.

| Control | What it does | Range (default) |
|---|---|---|
| Hover outline | Outline the camera under the mouse. | off/on (on) |

## Multicam Switcher

![Switcher view: the program picture above four camera thumbnails, with the Multicam Switcher controls in the panel](images/transform-multicam-switcher.webp)
*Multicam Switcher: cut between up to nine cameras, each cut with its own transition*

Cuts between cameras like a live switcher. Goes on a Multicam track in front of the camera tracks; its Camera envelope is the cut list and each cut carries its own transition. Switcher view shows the program with every camera underneath and the live one outlined in red. Set it up and cut with the Larry Seyer Video Effects - Multicam action (number keys or clicks in the video window).

**Goes on:** a track. With an item selected, the panel puts it on that item's track. Preset name: `LS Transform: Multicam Switcher`.

The Multicam window adds this to a new *Multicam* track in front of your cameras. Its **Camera** envelope is your cut list. See [The multicam switcher](13-multicam.md) for setup, switching and editing cuts.

| Control | What it does | Range (default) |
|---|---|---|
| Camera | Camera on air. Its envelope holds the cuts: each point switches to that camera. A cut made in the Multicam window also carries its transition in the point's value, just above the camera number (2.0288 is camera 2 with a 15-frame cross dissolve), so it moves with the point. | 1 to 9 (1) |
| View | Program shows the edit (what renders). Switcher shows the program with all cameras underneath, for cutting; the Multicam action sets it back to Program when you close it. | Program, Switcher (default: Program) |
| Transition | How the switch happens at Camera points with a whole-number value (typed by hand). Cuts made in the Multicam window carry their own transition. | Cut, Cross dissolve, Dip to black, Dip to white, Additive dissolve, Blur dissolve, Luma dissolve, Push, Slide in, Slide out, Split open, Squeeze (default: Cut) |
| Transition frames | Length of the transition in frames (for whole-number Camera points). | 1 to 120 (12) |
| Direction | Direction for Push, Slide, Split and Squeeze (for whole-number Camera points). | Left, Right, Up, Down (default: Left) |
| Smoothness | How the transition speeds up and slows down. | Linear, Smooth, Ease in, Ease out (default: Smooth) |
| Motion blur | Motion blur for Push and Slide. | 0 to 1 (0.5) |
| Source | Camera tracks: each camera on its own track, marked with a Multicam Camera effect. Multiview: one recording with the cameras in a grid, on the track directly behind. | Camera tracks, 2x2 multiview, 3x3 multiview (default: Camera tracks) |
| Edge trim | With a multiview recording: cuts this fraction off each cell's edges to hide dividers. | 0 to 0.05 (0.004) |
| Camera names | Show each camera's track name in switcher view. | off/on (on) |

**Try this:**

- *Switcher view while cutting*: View Switcher.
- *2x2 multiview recording*: Source 2x2 multiview.

**Tips:**

- Run the Larry Seyer Video Effects - Multicam action: select your camera tracks and click Set up, then play and press 1-9 or click a camera in the video window.
- Edit cuts on the Camera envelope: drag a point to move a cut with its transition. To change a cut's camera or transition, use the Multicam window (stopped, a number changes the shot at the cursor); typing a whole number into a point makes it use the Transition controls.
- Transitions play and render in order; when you jump the play cursor into one, it shows as a straight cut.

## Multiview Camera Select

![One camera (a river) from a four-camera multiview recording full screen with a second camera (sunflowers) inset in the corner; the panel shows camera, grid and layout controls](images/transform-multiview-camera-select.webp)
*Multiview Camera Select: turn a four-camera multiview recording into a multicam edit*

Turns a multiview recording (four cameras in one frame) into a multicam edit: show one camera full screen, two side by side, or one inset over another. Put it on each item and pick the camera, then crossfade items for transitions.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Multiview Camera Select`.

Use this when the cameras were recorded into one picture as a grid. The other route is setting the Multicam Switcher's *Source* to *2x2 multiview* or *3x3 multiview* (see [The multicam switcher](13-multicam.md)).

| Control | What it does | Range (default) |
|---|---|---|
| Camera | Camera to show. 2x2: 1 top-left, 2 top-right, 3 bottom-left, 4 bottom-right. 0 shows the whole multiview. | 0 to 9 (1) |
| Multiview grid | Layout of the multiview recording. | 2x2 (4 cameras), 3x3 (9 cameras), Side by side (2), Stacked (2) |
| Punch in | Punch in on the chosen camera. | 1 to 3 (1) |
| Pan X | With punch-in: which part of that camera shows, -1 left to 1 right. | -1 to 1 (0) |
| Pan Y | -1 top to 1 bottom. | -1 to 1 (0) |
| Edge trim | Cuts this fraction off each camera's edges to hide multiview dividers. | 0 to 0.05 (0.004) |
| Sharpen | Restores crispness when a quarter is enlarged (costs speed at 4K). | 0 to 1 (0) |
| Layout | One camera, two side by side, or one inset over another. | Single camera, Two-up, Picture-in-picture (default: Single camera) |
| Second camera | Second camera for Two-up and Picture-in-picture. | 1 to 9 (2) |
| Two-up split | Where the two-up divides the frame. | 0.2 to 0.8 (0.5) |
| Gap | Gap between two-up panels, fraction of frame width. | 0 to 0.05 (0.006) |
| Inset corner | Corner for the inset camera. | Top left, Top right, Bottom left, Bottom right (default: Bottom right) |
| Inset size | Inset width, fraction of frame width. | 0.1 to 0.6 (0.32) |

**Try this:**

- *Camera 2 full screen*: Camera 2.
- *Guitar close-up from camera 1*: Camera 1, Punch in 1.8, Pan X 0.4, Pan Y 0.3, Sharpen 0.4.
- *Cameras 1 and 4 side by side*: Layout Two-up, Camera 1, Second camera 4.

**Tips:**

- Split the recording at every cut and set the camera on each item.
- Crossfade neighbouring items and put a Transition effect on the track for dissolves or pushes between cameras.

## Pan & Zoom

![A northern lights scene zoomed in partway through a pan and zoom move; the panel shows start and end zoom, position, duration and easing](images/transform-pan-zoom.webp)
*Pan & Zoom: a slow move across a photo or shot, with start and end framing*

Slow pan and zoom across a photo, screenshot or shot. Set the start and end framing; the move runs for the duration, counted from the item start (item FX) or from the start time (track FX).

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Pan & Zoom`.

On a still picture the panel makes the picture hold for the whole item, so the move runs once, smoothly, from the start of the item to the end. This effect was called something else before 1.0.4; projects that use the old preset name still load it.

| Control | What it does | Range (default) |
|---|---|---|
| Start zoom | Zoom at the start (1 = whole picture). | 1 to 5 (1) |
| Start X | Start framing: -1 left edge, 1 right edge. | -1 to 1 (0) |
| Start Y | Start framing: -1 top, 1 bottom. | -1 to 1 (0) |
| End zoom | Zoom at the end. | 1 to 5 (1.35) |
| End X | End framing, -1..1. | -1 to 1 (0.3) |
| End Y | End framing, -1..1. | -1 to 1 (-0.2) |
| Duration (s) | Length of the move in seconds; set it to the item length. | 0.1 to 120 (6) |
| Start time (s) | Track FX only: project time in seconds when the move starts. On an item the move starts at the item start. | 0 to 3600 (0) |
| Easing | How the move speeds up and slows down. | Linear, Smooth, Ease in, Ease out (default: Smooth) |

**Try this:**

- *Slow push in on a photo*: Start zoom 1, End zoom 1.25, End X 0, End Y 0, Duration (s) 8. Put on the photo item; set Duration to the item length.
- *Pan across a wide screenshot*: Start zoom 1.4, Start X -1, Start Y 0, End zoom 1.4, End X 1, End Y 0, Duration (s) 6.

## Picture-in-Picture & Logo

![A round picture-in-picture bubble of a cloudy sky with a white border in the lower left corner over a spring stream, with the placement controls in the panel](images/transform-picture-in-picture-logo.webp)
*Picture-in-Picture & Logo: corners, circles, borders and animated entrances*

Places this clip, screenshot or logo in a corner or anywhere on screen, with rounded or circular framing, border, shadow and an entrance animated by the item fade handles.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Picture-in-Picture & Logo`.

On a logo with a see-through background, the border follows the outline of the logo (holes included) instead of drawing a box around it. Ordinary video keeps a rectangular border.

| Control | What it does | Range (default) |
|---|---|---|
| Corner | Where the box sits on screen. | Top left, Top, Top right, Left, Center, Right, Bottom left, Bottom, Bottom right (default: Bottom right) |
| Size | Box width as a fraction of frame width. | 0.02 to 1 (0.3) |
| Margin | Gap from the frame edges, fraction of frame height. | 0 to 0.3 (0.04) |
| Nudge X | Fine nudge in frame widths. | -1 to 1 (0) |
| Nudge Y | Fine nudge in frame heights. | -1 to 1 (0) |
| Aspect | Box shape. Source keeps the clip's own shape; Circle shape always uses 1:1. | Source, 16:9, 4:3, 1:1, 9:16, 4:5 (default: Source) |
| Zoom inside | Zoom into the clip inside the box. | 1 to 4 (1) |
| Pan inside X | Which part of the clip shows when zoomed or cut to another shape: -1 left, 1 right. | -1 to 1 (0) |
| Pan inside Y | -1 top, 1 bottom. | -1 to 1 (0) |
| Shape | Rectangle, rounded rectangle or circle. | Rectangle, Rounded, Circle (default: Rounded) |
| Corner radius | Rounding for the Rounded shape, fraction of the shorter side. | 0 to 0.5 (0.12) |
| Border width | Border width, fraction of frame height (0 = none). | 0 to 0.03 (0.003) |
| Border color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Shadow opacity | Shadow strength; the shadow follows the shape and any PNG transparency. | 0 to 1 (0.5) |
| Shadow distance | How far the shadow falls from the picture. | 0 to 0.1 (0.008) |
| Shadow angle | Direction the shadow falls, in degrees. | -180 to 180 (120) |
| Shadow softness | How soft the shadow's edge is. | 0 to 0.1 (0.02) |
| Opacity | 0 invisible, 1 solid. | 0 to 1 (1) |
| Use image transparency | Keep PNG transparency (logos). Turn off to show the image's transparent areas as black. | off/on (on) |
| Entrance | Entrance animation. It plays during the item fade-in and runs backwards during the fade-out. | None, Fade, Slide in, Pop, Zoom, Rise (default: Fade) |
| Animate with | Item fades: the item's fade handles drive the animation. Manual: Manual amount does (0 hidden, 1 shown). | Item fades, Manual (default: Item fades) |
| Manual amount | Used when Animate with is Manual: 0 hidden, 1 fully shown. Keyframe it for custom timing. | 0 to 1 (1) |

**Try this:**

- *Logo bug, bottom right*: Corner Bottom right, Size 0.12, Shape Rectangle, Border width 0, Shadow opacity 0.4, Entrance Fade, Use image transparency 1. Put on the logo PNG item, on a track in front of the video. Give the item 0.5 s fades.
- *Round webcam bubble*: Corner Bottom left, Size 0.22, Shape Circle, Border width 0.004, Entrance Pop. Put on the webcam item; use Zoom inside and Pan to frame the face.
- *Screenshot card sliding in*: Corner Center, Size 0.6, Shape Rounded, Corner radius 0.04, Entrance Slide in.

**Tips:**

- Use this instead of REAPER's stock Image overlay preset.
- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.

## Reframe & Letterbox

![A vertical phone clip fitted into a wide frame over a blurred copy of itself, with the Reframe & Letterbox controls in the panel](images/transform-reframe-letterbox.webp)
*Reframe & Letterbox: fit, fill or letterbox any shape of footage*

Fits or fills the frame from any source shape, with pan for choosing what stays in view. Use it for vertical short-form video from widescreen footage, blurred-background fills, and cinematic letterbox bars.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Reframe & Letterbox`.

This is the effect to use in a vertical or square project. REAPER fits a wide clip inside a tall frame with bars, so a 16:9 clip in a 1080x1920 project shows as a band across the middle. Add Reframe to the clip to fill the frame and choose which part shows.

| Control | What it does | Range (default) |
|---|---|---|
| Mode | Fill crops to cover the frame, Fit shows the whole picture, Stretch distorts to fill. | Fill (crop), Fit (show all), Stretch |
| Pan X | With Fill: which part stays visible, -1 left to 1 right. | -1 to 1 (0) |
| Pan Y | With Fill: -1 top to 1 bottom. | -1 to 1 (0) |
| Zoom | Extra zoom on top of the fit. | 0.25 to 4 (1) |
| Fit background | What fills the empty area in Fit mode. | Black, Blurred copy, Solid color (default: Blurred copy) |
| Background color | Color picker: click the swatch to choose the color. | any color (default #000000) |
| Letterbox bars | Cinematic bars drawn over the picture. | None, 2.39:1 Cinemascope, 2:1, 1.85:1, 4:3, 1:1 (default: None) |
| Bar opacity | Bar darkness. | 0 to 1 (1) |

**Try this:**

- *Vertical Short from 16:9 footage*: Mode Fill (crop), Pan X 0. Set the project video size to 1080x1920 first; keyframe Pan X to follow the action.
- *Fit with blurred background*: Mode Fit (show all), Fit background Blurred copy.
- *Cinemascope bars*: Mode Fill (crop), Letterbox bars 2.39:1 Cinemascope.

## Transform

![A vineyard shot as a tilted card with a border and drop shadow over a cloudy sky; the panel shows position, scale and rotation controls](images/transform-transform.webp)
*Transform: position, scale, rotation, crop, border and shadow*

Position, scale, rotate, crop, round corners, border and drop shadow in one pass. Keyframe any control with envelopes.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Transform`.

| Control | What it does | Range (default) |
|---|---|---|
| Position X | Horizontal offset in frame widths: 0 centered, 0.5 moves it half a frame right. | -1.5 to 1.5 (0) |
| Position Y | Vertical offset in frame heights: positive moves down. | -1.5 to 1.5 (0) |
| Scale | Size relative to the whole picture fitting the frame: 1 fits, 0.5 is half size. | 0 to 5 (1) |
| Stretch X | Extra horizontal stretch (1 = none). | 0.1 to 4 (1) |
| Stretch Y | Extra vertical stretch (1 = none). | 0.1 to 4 (1) |
| Rotation | Rotation in degrees, clockwise. | -720 to 720 (0) |
| Anchor X | Pivot for rotate and scale: -1 left edge, 0 center, 1 right edge of the picture. | -1 to 1 (0) |
| Anchor Y | Pivot for rotate and scale: -1 top edge, 0 center, 1 bottom edge of the picture. | -1 to 1 (0) |
| Crop left | Fraction of the picture cut off the left. Cropping does not re-center the picture. | 0 to 0.95 (0) |
| Crop right | Fraction cut off the right. | 0 to 0.95 (0) |
| Crop top | Fraction cut off the top. | 0 to 0.95 (0) |
| Crop bottom | Fraction cut off the bottom. | 0 to 0.95 (0) |
| Opacity | 0 invisible, 1 solid. | 0 to 1 (1) |
| Flip horizontal | Mirror the picture left to right. | off/on (off) |
| Flip vertical | Turn the picture upside down. | off/on (off) |
| Corner radius | Corner rounding as a fraction of the shorter side; 0.5 makes a pill or circle. | 0 to 0.5 (0) |
| Border width | Border width as a fraction of frame height (0.005 is a thin line at any resolution). | 0 to 0.05 (0) |
| Border color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Shadow opacity | Drop shadow strength (0 = off). | 0 to 1 (0) |
| Shadow distance | Shadow offset, fraction of frame height. | 0 to 0.1 (0.012) |
| Shadow angle | Direction the shadow falls in degrees: 90 straight down, 135 down-left, 45 down-right. | -180 to 180 (135) |
| Shadow softness | Blur of the shadow edge, fraction of frame height. | 0 to 0.1 (0.02) |
| Background | What shows around the picture when it is smaller than the frame. | Tracks behind, Black, Blurred copy, Solid color (default: Tracks behind) |
| Background color | Color picker: click the swatch to choose the color. | any color (default #000000) |

**Try this:**

- *Picture-in-picture, top right*: Scale 0.35, Position X 0.3, Position Y -0.28, Corner radius 0.06, Border width 0.004, Shadow opacity 0.6. Put on the inset clip's item, on a track in front of the main video.
- *Tilted card*: Scale 0.6, Rotation -6, Corner radius 0.05, Border width 0.006, Shadow opacity 0.7.
- *Animated zoom-out*: Scale 1.5. Keyframe Scale at 1.5 at the item start and 1 two seconds later.

**Tips:**

- On an item it changes only that clip; on a track it changes everything on the track.
- For moves, keyframe Position, Scale and Rotation; the keyframes are ordinary REAPER envelopes.

## Zoom to Region

![A screen recording zoomed in on the panel's color wheels, with the Zoom to Region controls in the panel](images/transform-zoom-to-region.webp)
*Zoom to Region: zoom into any part of a screen recording*

Smoothly zooms into a chosen rectangle, ideal for showing a control in a screen recording. Drag the item fade-in and fade-out to set how long the zoom in and out take, or automate the amount.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Transform: Zoom to Region`.

Draw the area to zoom into on the frame pad. The zoom in and out follow the item fades unless you set *Animate with* to *Manual*.

| Control | What it does | Range (default) |
|---|---|---|
| Region left | Left edge of the zoom region, fraction of the picture width. | 0 to 1 (0.3) |
| Region top | Top edge, fraction of picture height. | 0 to 1 (0.3) |
| Region width | Region width, fraction of picture width. | 0.02 to 1 (0.4) |
| Region height | Region height, fraction of picture height. | 0.02 to 1 (0.4) |
| Animate with | Item fades: zooms in over the fade-in and out over the fade-out. Manual: Manual amount controls it. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 whole picture, 1 zoomed into the region. | 0 to 1 (1) |
| Easing | How the zoom speeds up and slows down. | Linear, Smooth, Ease in, Ease out (default: Smooth) |
| Show region outline | Draws the region outline while you set it up. Turn it off before rendering. | off/on (off) |

**Try this:**

- *Zoom into a control*: Region left 0.05, Region top 0.1, Region width 0.3, Region height 0.2, Animate with Item fades. Split the screen recording so one item covers the zoom; its fade-in is the zoom-in time, its fade-out the zoom-out time.

**Tips:**

- The region is grown to the frame shape so the picture never stretches.
- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.
- The region grows around its center to the frame shape. A tall strip (such as the whole right half) grows back to the full frame and does not zoom; for 2x on the right half use left 0.5, top 0.25, width 0.5, height 0.5.
