---
title: "Titles, lower thirds and credits"
description: "Title cards, lower thirds and rolling credits that take their text from the item name."
slug: 09-titles
---

# 9. Titles, lower thirds and credits

Titles were the reason I started this pack. All three title effects take their **text from the item name**. Type `|` where you want a new line, so `Jane Doe | Director` gives you a name and a role underneath. For Lower Third and Title & Subtitle, the **item's fade-in and fade-out** set how long the title takes to animate on and off. Scrolling Credits rolls over its own **Duration** instead.

The quickest way to make one is the **+ Lower third** or **+ Title** button at the top of the panel. It makes a transparent title item 5 seconds long at the edit cursor (or over the time selection, if you have one), with half-second fades, on a track named **Titles**. It uses the first Titles track that has nothing at that time and only adds a new one, in front of everything, when they're all busy. The new item is selected, and the panel shows a text box where you type the title. The Video window catches up about a third of a second after you stop typing.

If you pick a title effect from the library while no item is selected, the panel makes the same kind of title item for you. With an item selected, it goes on that item.

The Font menus name styles rather than fonts (Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono, Heavy display). Each style uses a font that comes with your computer's operating system, picked when the panel installs the presets on that computer.

**In this chapter:** [Lower Third](#lower-third), [Scrolling Credits](#scrolling-credits), [Title & Subtitle](#title-subtitle)

## Lower Third

![A lower third reading Jane Doe, Director of Photography, over a sunlit river, with style, font and color controls in the panel](images/title-lower-third.webp)
*Lower Third: name and title from the item name, animated by the item fades*

Name and subtitle bar for the lower part of the screen. Name the item "Name | Subtitle". Drag the item fade-in and fade-out to set how long it animates on and off.

**Goes on:** an item. If no item is selected when you pick it, the panel makes a title item for it. Preset name: `LS Title: Lower Third`.

**Text:** from the item name, in the form `Name | Subtitle`. Use `|` to start a new line.

The quickest way to make one is the **+ Lower third** button, which starts with the text `Your Name | Subtitle`.

| Control | What it does | Range (default) |
|---|---|---|
| Style | Look of the bar. | Bar with accent, Pill, Minimal line, Accent block (default: Bar with accent) |
| Align | Left, center or right. | Left, Center, Right (default: Left) |
| Side margin | Distance from the side, fraction of frame width. | 0 to 0.4 (0.06) |
| Height on screen | Vertical center of the bar, fraction of frame height (0.8 is low on screen). | 0 to 1 (0.8) |
| Text size | Name text height, fraction of frame height. | 0.015 to 0.15 (0.05) |
| Subtitle size | Subtitle size relative to the name. | 0.3 to 1 (0.6) |
| Bar | Color picker: click the swatch to choose the color. | any color (default #12141A) |
| Bar opacity | Bar opacity. | 0 to 1 (0.85) |
| Accent | Color picker: click the swatch to choose the color. | any color (default #3DDEA8) |
| Text | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Font | Lettering style. Each style uses a font that comes with your computer. | Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono, Heavy display (default: Clean sans) |
| Bold name | Bold name. | off/on (on) |
| Animation | Animation; plays over the item fade-in and reverses over the fade-out. | Slide, Wipe, Fade, Pop (default: Slide) |
| Animate with | Item fades or Manual amount. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 hidden, 1 shown. | 0 to 1 (1) |

**Try this:**

- *Guest name*: Style Bar with accent, Align Left. Item name: "Jane Doe | Director". Item fades 0.5 s.
- *Centered pill*: Style Pill, Align Center, Font Modern sans.

**Tips:**

- Use the panel's + Lower third button, or put it on a transparent title item. The text is the item name; | starts the subtitle.
- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.

## Scrolling Credits

![End credits rolling up over a dimmed northern lights scene, with speed, font and backdrop controls in the panel](images/title-scrolling-credits.webp)
*Scrolling Credits: end credits that roll up or crawl across*

Rolling end credits or a sideways news-style crawl. Name the item with lines separated by "|"; a line like "Camera: Sam Taylor" becomes two columns. Set the duration to the item length.

**Goes on:** an item. If no item is selected when you pick it, the panel makes a title item for it. Preset name: `LS Title: Scrolling Credits`.

**Text:** from the item name, in the form `Line one | Role: Name | ...`. Use `|` to start a new line.

Each line of the item name is one line of credits; use `|` between lines. Set **Duration** to the length of the item so the roll fills it. Title items made with 1.1.8 hold the picture for the whole item, so the roll no longer starts over every 5 seconds.

| Control | What it does | Range (default) |
|---|---|---|
| Mode | Roll up the screen, or crawl sideways along the bottom. | Roll up, Crawl left (default: Roll up) |
| Duration (s) | Seconds for the whole roll; set it to the item length. | 1 to 600 (10) |
| Text size | Text height, fraction of frame height. | 0.015 to 0.15 (0.045) |
| Line spacing | Line spacing. | 1 to 3 (1.6) |
| Font | Lettering style. Each style uses a font that comes with your computer. | Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono, Heavy display (default: Modern sans) |
| Text | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Role text | Color picker: click the swatch to choose the color. | any color (default #B2B2B2) |
| Backdrop | Darkening or color behind the text. | None, Dim picture, Solid color (default: Dim picture) |
| Backdrop color | Color picker: click the swatch to choose the color. | any color (default #000000) |
| Backdrop opacity | Backdrop opacity. | 0 to 1 (0.6) |

**Try this:**

- *End credits*: Mode Roll up, Duration (s) 12. Item name: "Our Show | Director: Jane Doe | Camera: Sam Taylor | Thanks for watching".

**Tips:**

- Separate lines with |. A line with a colon, like "Director: Jane Doe", becomes two columns.
- The roll starts with the text just below the frame and ends with it just above. Allow about 1.5 s per line. Item fades have no effect.

## Title & Subtitle

![A title card reading Golden Hour, Episode 3: Light and color, over a dimmed sunset meadow, with font, backdrop and animation controls in the panel](images/title-title-subtitle.webp)
*Title & Subtitle: title cards that rise, zoom, fade or type on*

Large centered title with an optional subtitle and backdrop. Name the item "Title | Subtitle". Item fades animate it in and out.

**Goes on:** an item. If no item is selected when you pick it, the panel makes a title item for it. Preset name: `LS Title: Title & Subtitle`.

**Text:** from the item name, in the form `Title | Subtitle`. Use `|` to start a new line.

The quickest way to make one is the **+ Title** button, which starts with the text `Title | Subtitle`.

| Control | What it does | Range (default) |
|---|---|---|
| Height on screen | Vertical position, fraction of frame height. | 0 to 1 (0.5) |
| Title size | Title text height, fraction of frame height. | 0.02 to 0.3 (0.1) |
| Subtitle size | Subtitle size relative to the title. | 0.15 to 1 (0.4) |
| Title color | Color picker: click the swatch to choose the color. | any color (default #FFFFFF) |
| Subtitle color | Color picker: click the swatch to choose the color. | any color (default #D9D9D9) |
| Backdrop | Darkening, color or gradient behind the text. | None, Dim picture, Solid color, Bottom gradient (default: Dim picture) |
| Backdrop color | Color picker: click the swatch to choose the color. | any color (default #000000) |
| Backdrop opacity | Backdrop opacity. | 0 to 1 (0.45) |
| Font | Lettering style. Each style uses a font that comes with your computer. | Clean sans, Modern sans, Geometric sans, Serif, Humanist sans, Mono, Heavy display (default: Modern sans) |
| Bold | Bold title. | off/on (on) |
| Text shadow | Soft text shadow. | off/on (on) |
| Animation | Fade, rise, zoom or typewriter (types the text over the fade-in). | Fade, Rise, Zoom, Typewriter (default: Rise) |
| Animate with | Item fades or Manual amount. | Item fades, Manual (default: Item fades) |
| Manual amount | Manual mode: 0 hidden, 1 shown. | 0 to 1 (1) |

**Try this:**

- *Episode title*: Animation Rise, Font Modern sans, Backdrop Dim picture. Item name: "The Spice of Life | The Larry Seyer Show".
- *Typewriter*: Animation Typewriter, Font Mono, Backdrop None.

**Tips:**

- Use the panel's + Title button. The text is the item name; | starts the subtitle.
- If the item's fades already make a crossfade, set Animate with to Manual and keyframe Manual amount.
