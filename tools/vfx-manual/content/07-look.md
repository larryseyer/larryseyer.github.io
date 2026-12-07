---
title: "Look: film, glow, glitch and motion"
description: "Film and retro looks, glow, glitch, sharpening, echo trails, beat-synced pulses and motion blur."
slug: 07-look
---

# 7. Look: film, glow, glitch and motion

These effects change the character of the picture: film grain, an old-TV look, glow, glitches, sharpening, echo trails, a pulse in time with the music and motion blur. They all go on an item or a track.

Most of them have an amount or mix control, so you can take them from a hint to a lot. They're also good candidates for keyframes: a Glitch that only fires on a hit, or a Beat Pulse that comes in at the chorus.

**In this chapter:** [Beat Pulse](#beat-pulse), [Echo Trails](#echo-trails), [Film Look](#film-look), [Glitch](#glitch), [Glow & Bloom](#glow-bloom), [Sharpen & Soften](#sharpen-soften), [VHS & Retro TV](#vhs-retro-tv), [Zoom & Motion Blur](#zoom-motion-blur)

## Beat Pulse

![A meadow on the beat with a zoom kick, a light flash and a red and blue color split; the panel shows pulse timing controls](images/look-beat-pulse.webp)
*Beat Pulse: zoom kicks, flashes and color split in time with the music*

Punches the picture in time with the music using the project tempo: zoom kicks, light flashes, color split and shake on every beat, half beat or bar.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Beat Pulse`.

| Control | What it does | Range (default) |
|---|---|---|
| Pulse on | How often it pulses, using the project tempo. | Every bar, Every 2 beats, Every beat, Every 1/2 beat, Every 1/4 beat (default: Every beat) |
| Decay | How fast each pulse fades, as a fraction of the interval. | 0.02 to 1 (0.35) |
| Offset (beats) | Moves pulses earlier or later, in beats. | -0.5 to 0.5 (0) |
| Zoom kick | Zoom kick size. | 0 to 0.3 (0.05) |
| Flash | Light flash strength. | 0 to 1 (0.25) |
| Color split | Color split on the hit. | 0 to 1 (0) |
| Shake | Shake on the hit. | 0 to 1 (0) |
| Flash color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |

**Try this:**

- *Kick on every beat*: Pulse on Every beat, Zoom kick 0.05, Flash 0.2.
- *Bar accents*: Pulse on Every bar, Zoom kick 0.1, Flash 0.5, Color split 0.5.

**Tips:**

- Uses the project tempo and time signature: set them to match the song.

## Echo Trails

![A hot-air balloon leaving glowing spinning echo trails across the sky during playback, with the Echo Trails controls in the panel](images/look-echo-trails.webp)
*Echo Trails: dreamy echoes and spinning trails*

Moving subjects leave fading echoes behind them, with optional zoom or spin drift for psychedelic tunnels.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Echo Trails`.

Echo Trails starts fresh after you jump the play cursor, so you won't see a ghost of where you were before.

| Control | What it does | Range (default) |
|---|---|---|
| Trail length | Trail length (0 none, 0.95 very long). | 0 to 0.98 (0.8) |
| Mode | Blend smears every moving part; Additive glow keeps only the trails that are brighter than the picture, adding light where they cross. | Blend, Additive glow (default: Blend) |
| Zoom drift | Trails zoom in or out over time. | -0.05 to 0.05 (0) |
| Spin drift | Trails rotate over time, degrees per frame. | -5 to 5 (0) |

**Try this:**

- *Dreamy echoes*: Trail length 0.85.
- *Psychedelic tunnel*: Trail length 0.9, Mode Additive glow, Zoom drift 0.01, Spin drift 1.

## Film Look

![An autumn road with film grain, dust, warmth and widescreen bars, with the Film Look controls in the panel](images/look-film-look.webp)
*Film Look: grain, weave, flicker, dust and widescreen bars*

![Before and after split of the Film Look effect: the left half untouched, the right half with the effect](images/look-film-look-before-after.webp)
*Film Look: before and after*

Film grain, gate weave, flicker, dust and scratches, faded blacks, warmth, vignette and optional widescreen bars.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Film Look`.

| Control | What it does | Range (default) |
|---|---|---|
| Grain | Grain strength. | 0 to 1 (0.25) |
| Grain size | Grain size in pixels at 1080p. | 1 to 4 (1.5) |
| Gate weave | Frame wobble like a film projector. | 0 to 1 (0.3) |
| Flicker | Brightness flicker. | 0 to 1 (0.2) |
| Dust & scratches | Dust specks and occasional scratches. | 0 to 1 (0.3) |
| Faded blacks | Lifts black to this level. | 0 to 0.4 (0.08) |
| Warmth | Negative cooler, positive warmer. | -1 to 1 (0.2) |
| Vignette | Edge darkening. | 0 to 1 (0.35) |
| Bars | Widescreen bars. | None, 2.39:1, 1.85:1 (default: None) |

**Try this:**

- *Vintage film*: Grain 0.35, Dust & scratches 0.5, Faded blacks 0.12, Warmth 0.4.
- *Clean cinematic*: Grain 0.15, Gate weave 0, Flicker 0, Dust & scratches 0, Bars 2.39:1.

## Glitch

![A northern lights scene broken into shifted slices and color-split blocks by the Glitch effect](images/look-glitch.webp)
*Glitch: sliced, blocky, color-split digital glitches*

![Before and after split of the Glitch effect: the left half untouched, the right half with the effect](images/look-glitch-before-after.webp)
*Glitch: before and after*

Digital breakup: torn slices, displaced blocks and color splitting. Automate the amount for hits, or lock bursts to the beat.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Glitch`.

The default Amount is 0.75, which is clearly visible. Turn it down for something subtler, or keyframe it so it only hits on certain beats.

| Control | What it does | Range (default) |
|---|---|---|
| Amount | Overall strength; keyframe it for hits. | 0 to 1 (0.75) |
| Slice tearing | Torn horizontal slices. | 0 to 1 (0.6) |
| Block displacement | Displaced rectangles. | 0 to 1 (0.5) |
| Color split | Color channel splitting. | 0 to 1 (0.6) |
| Changes per second | How often the glitch pattern changes per second. | 1 to 30 (12) |
| Burst on each beat | Bursts on every beat of the project tempo. | off/on (off) |
| Seed | Changes the random pattern. | 0 to 100 (1) |

**Try this:**

- *Glitch on the beat*: Amount 0.7, Burst on each beat 1. Set the project tempo to the song first.

## Glow & Bloom

![Sunlit meadow grasses glowing with bloom around the bright areas, with intensity, threshold and radius in the panel](images/look-glow-bloom.webp)
*Glow & Bloom: stage-light bloom or a soft mist filter*

![Before and after split of the Glow & Bloom effect: the left half untouched, the right half with the effect](images/look-glow-bloom-before-after.webp)
*Glow & Bloom: before and after*

Bright parts bloom into a soft glow, or the whole image gets a dreamy diffusion like a mist filter.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Glow & Bloom`.

| Control | What it does | Range (default) |
|---|---|---|
| Mode | Bloom glows only bright areas; Soft diffusion blends a soft copy over everything (mist filter). | Bloom, Soft diffusion (default: Bloom) |
| Intensity | Glow strength. | 0 to 2 (0.6) |
| Threshold | Bloom: only parts brighter than this glow. | 0 to 1 (0.65) |
| Size | Glow size. | 0 to 1 (0.5) |
| Tint | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |

**Try this:**

- *Stage light bloom*: Mode Bloom, Intensity 0.8, Threshold 0.6.
- *Mist filter*: Mode Soft diffusion, Intensity 0.6.

## Sharpen & Soften

![A river scene softened to a dreamy look, with the Sharpen & Soften amount and radius in the panel](images/look-sharpen-soften.webp)
*Sharpen & Soften: crisp up footage or soften it*

![Before and after split of the Sharpen & Soften effect: the left half untouched, the right half with the effect](images/look-sharpen-soften-before-after.webp)
*Sharpen & Soften: before and after*

Crisps up soft or upscaled footage, or softens it for a gentler, diffused look. Positive amounts sharpen, negative amounts soften.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Sharpen & Soften`.

| Control | What it does | Range (default) |
|---|---|---|
| Amount | Positive sharpens, negative softens. | -1 to 2 (0.5) |
| Radius | Size of the detail affected (1 fine to 4 coarse). | 1 to 4 (1) |
| Threshold | Ignores differences below this so noise is not sharpened. | 0 to 0.2 (0.02) |

**Try this:**

- *Crisp up upscaled footage*: Amount 0.8, Radius 1.
- *Soft dreamy*: Amount -0.6, Radius 3.

## VHS & Retro TV

![A hot-air balloon with color bleed, scan lines, tracking noise and a play label, like an old home video](images/look-vhs-retro-tv.webp)
*VHS & Retro TV: color bleed, scan lines, tracking noise and a play label*

![Before and after split of the VHS & Retro TV effect: the left half untouched, the right half with the effect](images/look-vhs-retro-tv-before-after.webp)
*VHS & Retro TV: before and after*

Worn videotape: color bleed, soft picture, scanlines, noise, rolling tracking glitches and an optional PLAY label.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: VHS & Retro TV`.

| Control | What it does | Range (default) |
|---|---|---|
| Color bleed | Color fringing. | 0 to 1 (0.5) |
| Softness | Horizontal smear like tape. | 0 to 1 (0.5) |
| Scanlines | Scanline darkness. | 0 to 1 (0.3) |
| Noise | Noise. | 0 to 1 (0.25) |
| Tracking | Rolling tracking glitch band. | 0 to 1 (0.4) |
| Washed out | Washed-out color. | 0 to 1 (0.25) |
| PLAY label | Shows a PLAY label in the corner. | off/on (on) |

**Try this:**

- *Home video flashback*: Color bleed 0.6, Tracking 0.5, PLAY label 1.

## Zoom & Motion Blur

![An autumn road with a zoom blur bursting from the center, with mode, amount and center in the panel](images/look-zoom-motion-blur.webp)
*Zoom & Motion Blur: zoom bursts and directional blur*

![Before and after split of the Zoom & Motion Blur effect: the left half untouched, the right half with the effect](images/look-zoom-motion-blur-before-after.webp)
*Zoom & Motion Blur: before and after*

Radial zoom blur bursting from a point, or directional blur that streaks the picture at any angle.

**Goes on:** an item (just that clip) or a track (everything on the track). Preset name: `LS Look: Zoom & Motion Blur`.

| Control | What it does | Range (default) |
|---|---|---|
| Mode | Zoom blurs outward from a point; Directional streaks along an angle. | Zoom, Directional (default: Zoom) |
| Amount | Blur strength. | 0 to 1 (0.3) |
| Center X | Zoom center, -1 left to 1 right. | -1 to 1 (0) |
| Center Y | Zoom center, -1 top to 1 bottom. | -1 to 1 (0) |
| Angle | Directional angle in degrees. | -180 to 180 (0) |
| Quality | More samples look smoother but are slower. | 4 to 32 (16) |

**Try this:**

- *Burst from center*: Mode Zoom, Amount 0.5.
