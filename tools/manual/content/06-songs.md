---
title: "Songs: Arranging"
summary: "Pattern Blocks, the Pattern Pool, fills, lifts, banks and playing live."
---

## A tour of the Songs page

The Songs page is the arranger -- this is where you build a song of your own, and where you can go beyond what QuickPick offers. Four player lanes (P1 through P4) run as timelines of **Pattern Blocks**. Below or beside them is the **Pattern Pool**, under its own centred title: one column per player, showing that player's mode and style, and the section Blocks (**Intro**, **Verse**, **Chorus**, **Bridge**) you drag onto a lane. **Blank 120** is a silent style for building from nothing. If the timeline is empty, a faint line across the lanes says **Drag a section from below onto a lane**.

You can arrive here with a QuickPick pattern already on Player 1 (one looping Block, the other players empty) and add to it -- your changes save themselves to that QuickPick combination -- or start from a blank song: three-dot menu, **Song** group, **New**, then **New** in the **New Song?** dialog.

Along the ruler you'll find **Click**, **Undo**, **Redo** and **+** (a new blank pattern). The **edit cursor** is the green triangle. The **play cursor** is the yellow line. Under the bar ruler is the meter and tempo strip.

Follow-scrolling keeps the playhead in view while you play; if you scroll yourself, your scroll wins. You can zoom with pinch, the scroll wheel, or Z and Shift+Z on a keyboard.

With nothing selected in a pool column, you're browsing styles. With a Block selected, changing the column restyles that Block. You can mix styles in one song. Tap a Block's bar count to type a new length, and use the section-name picker to rename it.

::: iphone
On iPhone the page has three useful layouts: upright (a timeline per player), landscape, and a compact P1–P4 launcher.

![Songs page on an iPhone in the compact P1–P4 launcher layout](images/s26-iphone-songs-compact.png "The compact landscape Songs launcher, with P1 through P4 as large buttons.")
:::

::: mac
![Songs page with sections on Player 1, Intro through Bridge placed, and the yellow play cursor](images/s12-songs-page-cursors.png "Sections on Player 1, from Intro through Bridge. The yellow line is the play cursor.")
:::


## Placing, moving and resizing Blocks {#placing-moving-and-resizing-pills}

Drag a Pattern Block from the Pattern Pool onto a player's row. Blocks snap to bars.

- **The first Block on an empty lane starts at bar 1.** After that, a Block lands exactly where you drop it.
- **Gaps are legal.** If you leave space, that space plays silence for that player.
- **If Blocks collide:** the dropped Block keeps its landing. An earlier Block it overlaps is clipped back to the drop point. Later Blocks it overlaps ripple forward.

Move Blocks by dragging, or nudge them with the left and right arrow keys. The same landing rules apply.

You can resize in three ways: drag a single edge; type a new length (that numeric length stops at the next Block); or resize a group from the edge, which has its own adjacency rules.

Delete or Backspace removes a Block. Double-click an empty gap to select it, then Command+Delete (or the matching menu item) closes the gap.

## Block corners {#pill-corners}

Each Pattern Block has four corners and a mute:

- **Top left:** the bar count.
- **Top right: Loop.** On Player 1, the whole song repeats that section. On Players 2 through 4, only that Block loops.
- **Bottom left: Pre-Fill.** On the first Block, this adds a pre-roll bar. That's different from the count-in you get when recording into the Block Editor.
- **Bottom right: Post-Fill.**
- **Top centre: Mute.** A muted Block sends no MIDI and exports silent.

Fills follow the Block's energy and feel. The fill tint on a Block is not the same indication as the card's manual Fill button.

On a keyboard: L for loop, P for pre-fill, F for post-fill, and Command+M for mute.

Try this: loop a Chorus, then release it into a Post-Fill.

::: mac
![Close-up of a Chorus Pattern Block, with the four corner controls visible](images/s13-pill-corners.png "A Chorus Block. The four corners are the bar count and Loop at the top, Pre-Fill and Post-Fill at the bottom. Post-Fill is not turned on in this picture.")
:::

::: iphone
![Close-up of a Verse Pattern Block on an iPhone, with the four corner controls visible](images/s31-iphone-pill-corners.png "A Verse Block on P1 in iPhone portrait. The corners are the bar count and Loop at the top, Pre-Fill and Post-Fill at the bottom.")
:::


## The Block menu and working with many Blocks {#the-pill-menu-and-working-with-many-pills}

Right-click a Pattern Block, or press and hold it, for the Block menu: Edit, Mute, Move, Copy, Duplicate, Paste, Split (Option+S), Delete, Delete with Ripple, Rename (Command+R), Export MIDI, Energy Levels, Feel (As Written or Triplet), Playback Speed (1/4x to 4x — the Block keeps its length), and Colour (Shift+C).

You can rubber-band a group of Blocks, or Select All Blocks (Command+A). The multi-select menu can mute, move, copy, duplicate, paste, combine, delete, rename or export the group. **Combine** (Command+G) joins Blocks when the app is willing; it will decline when that wouldn't make sense.

You can also insert measures at the edit cursor (Command+I) and work with a time selection. Undo and Redo are one history for the whole app.

## Meter, tempo and lifts

Meter tags live in their own strip under the ruler. Long-press or right-click to insert a meter or set a tempo. Double-tap bar 1's tag to type the opening meter. When the app is a plug-in on Host Sync, it takes the host's tempo map instead.

A **lift** is a small drummer pickup into the next bar. Double-tap the ruler to place one (you'll see a caret), or press Command+L at the edit cursor. A lift is played on the groove's own voice and follows the Block's energy. You can't place a lift before bar 1, and a pattern with no snare or stick won't play one.

App Settings has **Auto Lifts** if you want them generated on a phrase length, with a short recipe for what the lift plays. From a controller, control change 18 places a lift.

Try a song with Auto Lifts every four bars, then compare that with a couple of hand-placed lifts.

## Playing a song live

When the transport is stopped, tapping a Pattern Block or a phrase tab jumps there. When it's playing, the tap is **armed** — a white ring blinks — and the jump happens according to **Launch Quantization**: Immediate, Next Beat, Next Bar, or End of Block. Tap again for the end of the bar; tap the playing Block to cancel.

**Auto Fill on Block Change** can throw a fill as you jump. You can loop a section until you're ready, then release it. Stop returns both cursors to the start of the current Block.

On iPhone, the phrase tabs are the main live surface.

## Songs, banks and set lists

Songs live in **banks** of slots **0 through 99**. The slot number is also the Program Change number, so a controller can recall a song by that number.

A Program Change sent with a Bank Select goes to that bank. One sent without a Bank Select uses the **MIDI bank**: the bank of the last song you loaded yourself (from the Song menu, the song arrows or Find Song), or the last Bank Select. Opening a QuickPick pattern with **Full App**, a **Save As** into another bank and importing a song or a bank don't move it.

From the three-dot menu's **Song** group you can New, Save, Save As, Rename, Load, Export and Delete. The bank grid is one column of a hundred slots; tap to load or save. A per-slot menu includes **Lock** -- a locked slot has a badge and can't be saved over or deleted.

The last bank, number 126, is the **QuickPick** bank. It holds 100 patterns, one for each combination of a QuickPick beat and kit: place 00 is **Basic + Dry 1**, place 23 is **Push + Vintage**, and place 99 is **Latin + Synth 9**. A place you haven't edited shows the name of its combination. Edits to a QuickPick pattern save themselves (see [Every combination is its own pattern](03-quick-pick-and-first-groove.md#every-combination-is-its-own-pattern)). Saving another song into one of its places asks first, because QuickPick then plays that song for that combination. The bank sits last in the Song menu, under a line, and you can rename it. Deleting the whole bank, after the usual question, puts all 100 combinations back to factory. To recall a QuickPick pattern from MIDI, send Bank Select 126 before the Program Change.

You can have up to 127 banks. Use the previous/next arrows, the add-bank button, and the bank menu (jump, add, rename, delete). The song stepper only steps to occupied slots and never wraps across banks. Tap the name for the bank list; hold the name to rename the song in place. In the three-dot menu, hold a bank's bar (or right-click it) to rename the bank in place. **Find Song** (Command+F on Mac and iPad) searches across banks.

The standalone app still remembers the last slot you were in, but that is not the first thing you see. If **Show QuickPick at startup** is on (the default), QuickPick opens first; **Full App** then puts you in the full app. Once you own the Full Unlock you can turn that switch off in App Settings, under **About** → **QuickPick**; the app then opens on the last song instead.

Try this: make a new bank, put three short songs in it, and step through them while the app is playing.

---

[Previous: Energy and Feel](05-energy.md) · [Index](index.md) · [Next: The Block Editor](07-pattern-editor.md)
