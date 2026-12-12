---
title: "QuickPick and Your First Groove"
summary: "Play in seconds, open the full app, then build your own song."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

## QuickPick: playing in seconds {#quick-pick-playing-in-seconds}

QuickPick is the opening screen after the splash, and it is always free. It's the fastest way to hear the instrument: choose a beat, choose a kit, and you're playing.

QuickPick's beats and sound presets are fixed choices. The full app is where you assign your own patterns and sound presets and build songs of your own by dragging Pattern Blocks onto the timeline.

Across the top is the header: the logo, the title **QuickPick** with **FREE TO PLAY** under it, the **Full App** button at the top right, and QuickPick's own three-dot menu beside it. The transport stays above QuickPick and works exactly as it does everywhere else: Play, tempo and the lock, the sync source, the meters and the spectrum.

The heading over the left (or top) list is **Beats**. The heading over the other list is **Drum Kits** -- those are sound presets. Beats and Drum Kits are separate choices. Change one and the other stays put, so any of the 10 beats works with any of the 10 kits, for 100 combinations.

The factory beats, as they appear on screen, are:

- Basic
- Buyoun
- Push
- Busy Beat
- Pretty Shuffle (the example I use throughout)
- Shuffle Push
- Waltz
- Waltz Swing
- Latin
- Shuffle

The factory kits are:

- Snappy
- Tight
- Beefy Rod
- Dry
- Vintage
- Dry Mallets
- Rods
- Hall Mallets
- Synth 9
- Synth 2

A fresh installation highlights **Pretty Shuffle** and **Dry**. Beats wear a warm sand colour and kits a cool teal. Each button shows its slot number and name; the chosen one gets an outline, a coloured edge on the left and a checkmark.

Each factory beat plays as its Verse, and it always loops, so it keeps playing until you stop it. A beat you pick while the transport is running keeps playing in its loop. A beat in 3/4, such as Waltz, sets the song to 3/4.

Choosing a kit loads that sound preset's sound, which takes a few seconds. While it loads, the button you tapped shows **Loading kit…**, the other buttons dim, and the footer reads **Loading** plus the kit name. Nothing else on the screen takes a tap until the kit is in, so tapping twice never loads it twice. The transport above stays live. When it's ready, a short message says the kit is ready.

The footer otherwise shows the selected beat and kit, joined with a plus sign -- for example, “Pretty Shuffle + Dry”. The beat's name is in the beats' sand colour and the kit's name in the kits' teal.

QuickPick remembers the last beat and kit you chose and the tempo you played it at, and it opens on that pair the next time. Highlighting it is not the same thing as a Song you have saved.

Choosing a kit in QuickPick is one Undo step. One Undo puts back every player the choice changed, the beat as it was, the tempo and meter, and the slot that was ticked before.

If every player a kit would load onto is locked, QuickPick says *Every player in that mode is locked. Nothing changed.*

::: mac
On an iPad, QuickPick uses the same layout as the Mac screenshot below.

![QuickPick with Pretty Shuffle and Dry selected, and the Full App button at the top right](images/s02-quick-pick.png "QuickPick with Pretty Shuffle and Dry selected. The Full App button at the top right reads Full version in this beta.")
:::

::: iphone
On an iPhone the layout follows the screen: in portrait, beats are on the left and kits on the right; in landscape, beats are the top row and kits are the bottom row. A list that doesn't fit scrolls within itself. Held sideways, a slot always shows its whole name -- the row scrolls sideways rather than cutting a name short -- and the screen keeps clear of the camera at the left edge.

![QuickPick on an iPhone in portrait, with Pretty Shuffle and Dry selected side by side](images/s23-iphone-quick-pick.png "iPhone portrait QuickPick: beats on the left, kits on the right, Pretty Shuffle and Dry selected, and the Full App button at the top right.")
:::

## The Fill button

The **Fill** button sits at the right end of the footer.

- **Tap it** for a fill on every player that is on. It's the same as pressing **Fill** on each player card, so a player that is off, or on **Asleep**, plays no fill.
- **Double-tap it, double-click it, or press and hold it** to start a drum solo on every player that can play a fill.
- **If any player is in a drum solo, a tap ends the solo on all of them.**

The button blinks slowly while a fill waits for its beat, lights steadily while the fill plays, and flashes fast during a drum solo. A Fill sent from MIDI (control change 21 on the control channel) lights it the same way. Like the rest of QuickPick, the Fill button stays free.

The compact plug-in window on iPhone and iPad has the same Fill button; see [Using the Plug-in in a Host](12-using-the-plugin.md#the-auv3-on-iphone-and-ipad).

## The Full App button

**Full App**, at the top right of QuickPick, is the one way from QuickPick into the full app. In the finished app it shows where a free trial stands, or that you own the full version. In this TestFlight beta it reads **Full version**, because a TestFlight copy already counts as the full version. You won't be asked to start a trial or buy anything.

Press **Full App** and you land on the **Players** page, where you can edit anything: the players, the arrangement, the kit, the mixer, or a brand-new song.

What you land on depends on whether you chose something in QuickPick this time:

- **If you chose a beat or a kit since QuickPick opened**, Full App opens that beat as a real song in the **QuickPick** bank. That bank is the last one, bank 126, and the app makes it the first time you use it. Beats 1 to 10 are songs 1 to 10 of that bank. The first time, the song is the beat as one looping Pattern Block on Player 1, with the kit you chose, and Players 2 through 4 empty. After that, Full App on the same beat opens that song as you last saved it.
- **If you didn't choose anything**, Full App opens the song that's already there, unchanged.

If that place in the QuickPick bank holds a song you saved there yourself, the app asks first, for example **Replace song 3 in the QuickPick bank?** **Replace** puts the beat's song there; **Cancel** leaves everything as it was. A locked song there is never replaced.

The QuickPick bank shows up in the Song menu like any other bank, and you can rename it.

Opening a QuickPick song with **Full App** doesn't change the bank a MIDI Program Change uses. A Program Change with no Bank Select still loads from the bank you were on before. To call up a QuickPick song from MIDI, send Bank Select 126 first. See [Tempo, Sync and MIDI](11-tempo-sync-and-midi.md#controlling-the-app-from-midi).

You can reopen QuickPick from the full app's three-dot menu, or with the Q key in the default Larry Seyer Drums key scheme. With a keyboard, **Tab** switches between QuickPick and the full app. In QuickPick, Tab does what the **Full App** button does, so it still asks before it replaces a song.

## QuickPick's three-dot menu {#quick-picks-three-dot-menu}

QuickPick has its own short three-dot menu, beside the Full App button:

- **App Settings** opens the same App Settings window as the full app.
- **Full Version** does what the Full App button does. In this beta it reads **Owned** underneath.
- **Restore Purchases** sits under Full Version. In this beta there is nothing to restore.
- **Help and About** opens the About screen.
- **Online Manual** opens this guide in your browser.
- **Video Tutorials** opens the tutorial videos in your browser.
- **Submit Bug Report** opens the bug report form.

::: mac
![QuickPick's three-dot menu open, listing App Settings, Full Version, Restore Purchases, Help and About, Online Manual and Submit Bug Report](images/s45-quick-pick-menu.png "QuickPick's own three-dot menu. Full Version reads Owned in this beta.")
:::

::: iphone
![QuickPick's three-dot menu open on an iPhone in portrait](images/s46-iphone-quick-pick-menu.png "QuickPick's three-dot menu on iPhone, with Full Version reading Owned.")
:::

## Starting on QuickPick, or not {#starting-on-quick-pick-or-not}

**Show QuickPick at startup**, in the three-dot menu under **App Settings** → **QuickPick**, is on until you turn it off. In the finished app only someone who owns the full version can turn it off; in this beta you can.

- **On:** the app, and a new plug-in in a host, open on QuickPick, playing the pair you last chose.
- **Off:** the app opens on your last song instead. QuickPick stays in the three-dot menu.

A plug-in in a saved host project reopens the way the project was saved, in QuickPick or in the full app.

## MIDI and your own slots

If you have a MIDI controller, there is a QuickPick MIDI channel so you can change slots from any screen. A fast burst of notes chooses once, so the kit loads only once.

To save your own beat or kit into a slot, right-click or press and hold. If a Drums pattern is playing, you'll see “Save” plus that name plus “here”. If you've already replaced a factory slot, you can also “Restore factory beat” or “Restore factory preset”. Saving over a slot you already saved yourself asks “Replace slot …?” first. Slots you saved are marked **Yours**. If another copy of Larry Seyer Drums on the same device (for example the app beside its plug-in) deletes a slot's saved copy, the slot shows **Missing** within a second.

The compact AUv3 window on iPhone and iPad *is* a QuickPick view; see [Using the Plug-in in a Host](12-using-the-plugin.md).

## Build your own song

QuickPick is only a starting point. In the full app you are not limited to those ten beats and ten kits, and you don't have to keep the song **Full App** made for you. You can build a new arrangement -- or start from a blank timeline -- and drag Pattern Blocks onto the song.

Once you've heard QuickPick and pressed **Full App**, try this:

1. Open the three-dot menu, open the **Song** group, and choose **New**. A dialog titled **New Song?** appears. It says you are starting an empty song, and that only unsaved changes to the current song are lost. Press **New**.
2. Open the **Songs** page. The timeline lanes are empty. Across them you'll see the hint **Drag a section from below onto a lane**. Below the lanes (or nearby, depending on the device) is the **Pattern Pool**: one column per player, with phrases you can drag in. After New Song, the pool starts on the **Blank 120** style, which is a silent style for building from nothing.
3. In Player 1's column, pick a style you want to play -- **Pretty Shuffle** is a good first try. (In the pool, style folders may still show a tempo in the name, such as Pretty Shuffle 120.)
4. Drag an **Intro**, then a **Verse**, a **Chorus**, another **Verse**, and a **Bridge** onto Player 1's Block row. The first Pattern Block on an empty lane starts at bar 1 and can set the tempo from that style. After that, a Block lands where you drop it. Gaps are allowed; a gap is silence for that player.
5. Press **Play** and listen. Tap a phrase tab to jump to a section.
6. Turn on **Post-Fill** on the Verse (the bottom-right corner of the Block) and listen to the fill into the next section.
7. Change one Block's energy and hear how the same notes feel different.
8. From the three-dot menu, open the **Song** group and use **Save As…** to put the song into a bank slot and give it a name.

You can also skip New Song and keep editing the QuickPick song: go to the Songs page and drag more sections onto Player 1, or onto Players 2 through 4, which started empty.

**Save is what makes an edit permanent.** If you only leave the page or switch songs without saving, you can lose the work you just did.

When you want a quick thrill, play the same arrangement at **Chilled**, then at **Energetic**, using the energy row.

On a Mac or iPad you drag with the mouse or trackpad (or a finger on iPad). On iPhone, press and drag. An upright iPhone shows a timeline per player; in compact landscape you'll use the P1–P4 launcher.

You'll find the rest of the arranger — Block corners, lifts, banks, launching sections live — in [Songs: Arranging](06-songs.md).

---

[Previous: Getting Started and Getting Sound](02-getting-started.md) · [Index](index.md) · [Next: Players](04-players.md)
