---
title: "QuickPick and Your First Groove"
summary: "Play in seconds, open the full app, then build your own song."
---

## QuickPick: playing in seconds {#quick-pick-playing-in-seconds}

QuickPick is the opening screen after the splash, and it is free forever on every copy, with no time limit. It's the fastest way to hear the instrument: choose a beat, choose a kit, and you're playing.

Across the top is the header: the QuickPick glyph, the title **QuickPick** with **FREE TO PLAY** under it, the **MIDI Learn** button, the **Full App** button, and QuickPick's own three-dot menu. The transport stays above QuickPick and works exactly as it does everywhere else: Play, tempo and the lock, the sync source, the meters and the spectrum.

The heading over the left (or top) list is **Beats**. The heading over the other list is **Drum Kits** -- those are Sound Presets, each a kit with its mix and effects. Beats and Drum Kits are separate choices: change one and the other stays put, so any of the 10 beats works with any of the 10 kits, for 100 combinations.

The beats are:

1. Basic
2. Buyoun
3. Push
4. Busy Beat
5. Shuffle
6. Shuffle Push
7. Pretty Shuffle
8. Waltz
9. Waltz Swing
10. Latin

The drum kits are:

1. Dry 1
2. Dry 2
3. Dry 3
4. Vintage
5. Sweet
6. Beefy
7. Open
8. Mallet
9. Synth 2
10. Synth 9

A fresh installation starts on **Basic** and **Dry 1**. Beats wear a warm sand colour and kits a cool teal. Each button shows its slot number and name; the chosen one gets an outline, a coloured edge on the left and a checkmark.

::: mac
On an iPad, QuickPick uses the same layout as the Mac screenshot below.

![QuickPick with Basic and Dry 1 selected, and the Full App button at the top right](images/s02-quick-pick.png "QuickPick with Basic and Dry 1 selected. MIDI Learn and Full App are at the top right, and Snare / Side Stick and Fill are at the right end of the footer.")
:::

::: iphone
On an iPhone the layout follows the screen: in portrait, beats are on the left and kits on the right; in landscape, beats are the top row and kits are the bottom row. A list that doesn't fit scrolls within itself. Held sideways, a slot always shows its whole name -- the row scrolls sideways rather than cutting a name short -- and the screen keeps clear of the camera at the left edge.

![QuickPick on an iPhone in portrait, with Basic and Dry 1 selected side by side](images/s23-iphone-quick-pick.png "iPhone portrait QuickPick: beats on the left, kits on the right, Basic and Dry 1 selected, and the Full App button at the top right.")
:::

## Choosing while it plays

Each combination of a beat and a kit is its own pattern (see [Every combination is its own pattern](#every-combination-is-its-own-pattern)). A factory beat plays its Verse on Player 1 and loops until you stop it.

- **With the transport stopped**, a choice takes effect at once.
- **While it plays**, a new beat or kit comes in on the next bar line, never part-way into a bar. The button you chose flashes until that bar line, then the highlight moves. You can tap again while it waits; the last tap wins. This follows **Recall Mode** in App Settings → **Songs** → **Song Recall**, which is **Next Bar** until you change it; with **Immediate**, a choice lands at once.
- **Choosing a kit** takes a moment, because the kit has to load. The kit that plays keeps playing while the new one loads. The button you tapped flashes and reads **Loading kit…**, the other buttons dim, and the footer reads **Loading** plus the kit name. A beat or kit you tap while it loads is kept, and the last one you tapped is chosen when the load is done. The transport above stays live.

**One tempo for QuickPick.** Every combination you choose plays at the QuickPick tempo, so changing the beat or the kit never changes the tempo. Set the tempo with the tempo field or tap tempo while Larry Seyer Drums owns the clock, and QuickPick keeps it, also after a quit. The QuickPick tempo never changes a song: **Full App** opens the song at its own tempo, and a tempo you set in the full app belongs to the song.

The footer names the combination that plays, joined with a plus sign -- for example, **Basic + Dry 1** -- with the beat's name in sand and the kit's name in teal. It takes the names from Player 1 of the pattern that plays. A combination you've edited is marked **· Yours**. A `*` means the pattern playing differs from what is saved for that combination, for example after a kit change from MIDI; choose the combination again and the `*` goes.

QuickPick remembers the last beat, the last kit and the QuickPick tempo, and it opens on them the next time. If every player a kit would load onto is locked, QuickPick says so and changes nothing.

## The Fill button

The **Fill** button sits at the right end of the footer.

- **Tap it** for a fill on every player that is on. It's the same as pressing **Fill** on each player card, so a player that is off, or on **Asleep**, plays no fill. With the transport stopped, a tap arms the fill for Play; tap again to disarm it.
- **Double-tap it, double-click it, or press and hold it** to start a drum solo on every player that can play a fill.
- **If any player is in a drum solo, a tap ends the solo on all of them.**

The button blinks slowly while a fill waits for its beat, lights steadily while the fill plays, and flashes fast during a drum solo. A Fill from MIDI lights it the same way: note 56 on the QuickPick Channel, or control change 21 on the control channel. A MIDI press plays a fill, never a drum solo. The Fill button is free for everyone.

The compact plug-in window on iPhone and iPad has the same Fill button; see [Using the Plug-in in a Host](12-using-the-plugin.md#the-auv3-on-iphone-and-ipad).

## The Snare / Side Stick button

Just left of **Fill** is the **Snare / Side Stick** button. It shows the snare sound that plays, and each tap switches it:

- **Snare** (grey) plays the snare as the beat was written.
- **Side Stick** (lit in teal) plays every snare hit as a side stick. Fills play no press rolls.

With the transport stopped, the change is immediate. While the beat plays, the new sound comes in on the next bar line, and the button flashes until then; a second tap before the line takes the change back.

It is one setting for QuickPick, not one per beat: the beats and kits you choose next keep it. A beat that already plays some side stick itself, such as Latin, keeps it. In the full app it is the Snare mode of the song's energy level, so **Full App** plays the same sound, and a tap on its own saves nothing. Its MIDI control is note 57 on the QuickPick Channel. On a narrow iPhone the lit button reads **Stick**. Like Fill, it is free for everyone.

## Every combination is its own pattern {#every-combination-is-a-song}

QuickPick is an index into the **QuickPick bank**, bank 126, the last bank. It holds 100 patterns, one for each combination of a beat and a kit. The place of a combination is its Program Change number, from 00 to 99: the beat's number sets the tens and the kit's number the ones, counting from 0. **Basic + Dry 1** is place 00, **Push + Vintage** is place 23 and **Latin + Synth 9** is place 99. Over QuickPick, the top bar's current-song readout shows the place and the combination, for example **23 · Push + Vintage**.

- **A factory combination** plays the beat's Verse on Player 1 as one looping Pattern Block, with the kit. Players 2, 3 and 4 have no Block.
- **An edited combination** can be a whole song: an intro, verses, choruses and bridges, on all four players. QuickPick plays it exactly as you left it, and an update never changes it.

**It saves itself.** During your trial and once you own the full version, an edit you make in the full app to a QuickPick pattern saves to its place about one second after you stop, and at once when you go back to QuickPick, load another song or quit. There is no Save step, and a QuickPick pattern never reads **Unsaved**. **Save** (Command-S) still works and writes it to its own place at once. Live control, such as MIDI, a host's tempo or Ableton Link, never saves.

You can also save any song into any of the 100 places from the full app with **Save As** or the Song bank grid. The app asks first, for example **Replace the QuickPick pair Push + Vintage?**, because QuickPick will then play that song for that combination.

## The button menus

Right-click a beat or kit button, or press and hold it, for its menu. Each row names a combination: the button you pressed with the lit button of the other list.

- **Save This Song to Push + Vintage** writes the song that plays now to that one combination, with no question, because a live show has no time for one. A notice says *Saved to Push + Vintage.* with **Undo**.
- **Rename Beat…** or **Rename Drum Kit…** gives the button a name of your own, for example **Studio Kit**. An empty name gives back the factory name.
- **Restore Factory Pair (Push + Vintage)** puts the factory beat and kit back for that combination.

Under a line are the button's four MIDI Learn rows (see [MIDI and QuickPick](#midi-and-quickpick)).

Saving, renaming and restoring come with the full version: during your trial and once you own the Full Unlock. Without it, those rows are grey and **Save This Song to** reads **Comes with the full version**.

## The Full App button

**Full App**, at the top right of QuickPick, is the way from QuickPick into the full app. Its second line says where you stand:

- **14-day trial** before you start your trial. The first press asks **Start the 14-Day Trial?** The 14 days start then and keep counting whether or not the app is open. QuickPick stays free whatever you decide.
- **12 days left** (and so on) while the trial runs, in yellow on its last day.
- **Full version** once you own the Full Unlock.
- **Purchase the Full App** after a trial that ended without a purchase. A press offers the Full Unlock, with **Restore Purchases** if you already bought it.

Where the full app opens:

- **If you chose a beat or a kit since QuickPick opened**, Full App opens the pattern of the combination that plays, exactly as it is: a factory combination, or your edited pattern.
- **If you didn't choose anything**, Full App goes back to the song you last had in the full app.

Either way, you land on the page you last used in the full app during this session -- Players, Songs, Sounds or Mixer -- with the player you last selected. The first time in a session, that is the Players page with Player 1.

Opening a QuickPick pattern with **Full App** doesn't change the bank a MIDI Program Change uses. A Program Change with no Bank Select still loads from the bank you were on. To call up a QuickPick pattern from MIDI, send Bank Select 126 first; for example, Bank Select 126 with Program Change 23 loads **Push + Vintage**. See [Tempo, Sync and MIDI](11-tempo-sync-and-midi.md#controlling-the-app-from-midi).

## Back to QuickPick

From the full app, **double-tap the page tab you're on** (Players, Songs, Sounds or Mixer) to go back to QuickPick; with a mouse, double-click it. The first tap acts as a normal tap, so nothing waits. You can also choose **QuickPick** in the three-dot menu, or press Q on a keyboard. **Tab** switches between QuickPick and the full app in the default key scheme; in QuickPick, Tab does what the **Full App** button does.

## QuickPick's three-dot menu {#quick-picks-three-dot-menu}

QuickPick has its own short three-dot menu, beside the Full App button:

- **App Settings** opens the same App Settings window as the full app.
- **Full Version** does what the Full App button does, with the button's line under it (**Owned** once you own the Full Unlock).
- **Restore Purchases** sits under Full Version. Use it on a new device, or after a reinstall, to bring back a Full Unlock you already bought.
- **Help and About** opens the About screen.
- **Online Manual** opens this manual in your browser.
- **Video Tutorials** opens the tutorial videos in your browser.
- **Submit Bug Report** opens the contact form on my website.

::: mac
![QuickPick's three-dot menu open, listing App Settings, Full Version, Restore Purchases, Help and About, Online Manual, Video Tutorials and Submit Bug Report](images/s45-quick-pick-menu.png "QuickPick's own three-dot menu.")
:::

::: iphone
![QuickPick's three-dot menu open on an iPhone in portrait](images/s46-iphone-quick-pick-menu.png "QuickPick's three-dot menu on iPhone.")
:::

## Starting on QuickPick, or not {#starting-on-quick-pick-or-not}

**Show QuickPick at startup**, in App Settings under **About** → **QuickPick**, is on until you turn it off. Only someone who owns the Full Unlock can turn it off; for everyone else the row is greyed and stays on.

- **On:** the app, and a new plug-in in a host, open on QuickPick with the combination you last chose, or **Basic** and **Dry 1** the first time.
- **Off:** the app opens on your last song instead. QuickPick stays in the three-dot menu.

A plug-in in a saved host project reopens the way the project was saved, in QuickPick or in the full app.

## MIDI and QuickPick {#midi-and-quickpick}

QuickPick has a MIDI channel of its own, the **QuickPick Channel**: channel **9** until you choose another, or **Off**. Set it in App Settings → **MIDI** → **MIDI Input Channels**, in the **QUICKPICK** panel. Notes on it choose QuickPick's buttons from any screen, even while the Larry Seyer Drums window is closed:

| Notes on the QuickPick Channel | Button |
|---|---|
| 36–45 | Beats 1–10 |
| 46–55 | Drum Kits 1–10 |
| 56 | Fill (a fill, never a drum solo) |
| 57 | Snare / Side Stick |

A note is a tap on its button. Notes that arrive together choose once, so a burst from a looper or a controller loads one kit. Notes on the QuickPick Channel never play a drum.

Drum notes on a player's own channel (Player 1 is channel 1 to begin with) play the drums of the kit that player has. From a host, that means a free copy gives you the ten QuickPick kits to play from your own MIDI tracks. On a Mac, set the sync lock to Internal so the QuickPick beat stays silent until you press Play, and only your track plays.

### MIDI Learn

Every beat button, every kit button, **Fill** and **Snare / Side Stick** can have a control of your own instead of its factory note: a note or a control change (CC), from a pad, a footswitch or a controller. There are two ways to set one.

**From a button.** Right-click the button or press and hold it. Its menu ends with four rows: **Learn MIDI**, the control it has now (for example **Control: Note 38**), **Reset to Default**, and **Clear**. Choose **Learn MIDI**, then play a note or move a control; the first one heard becomes that button's control. A tap anywhere, or ten seconds of nothing, cancels. On a phone, a hold on Fill is a drum solo, so use MIDI Learn mode for Fill.

**MIDI Learn mode.** Press the **MIDI Learn** button in the header, or press **Command+Shift+M** (Ctrl+Shift+M off Apple). Each DAW key scheme has its own key for it. A teal band under the header says what to do, and every button shows its control under its name. Tap or click a button to select it -- it doesn't play -- then play a note or move a control. The button stays selected, so a second control replaces the first. **Delete** (or **Clear** in the band) removes the selected button's control. **Esc**, the key again, the lit **MIDI Learn** button or **Done** ends the mode. With no button selected, playing your controller chooses buttons as usual, so you can check what each control does. In the full app, the key opens QuickPick with the mode on.

A learned control works only on the QuickPick Channel, whatever channel you learned it on. One control belongs to one button: learning it for a second button moves it, and a message says so. Bank Select (CC 0 and CC 32) can never be a button's control, so a looper's bank change is never learned. Learned controls are free for everyone, kept in a library backup, and shared by the app and its plug-ins on the same device.

## Who can do what

- **Everyone, free forever:** QuickPick's ten beats and ten kits, Fill, Snare / Side Stick, MIDI choice of every button, MIDI Learn, and drum notes from a host on the QuickPick kits.
- **During the trial and with the Full Unlock:** the full app, edited QuickPick patterns that save themselves, **Save This Song to**, renaming buttons, **Restore Factory Pair**, and recalling QuickPick patterns by Program Change.
- **Full Unlock owners:** everything above for good, turning off **Show QuickPick at startup**, and Kit Packs when they're offered.

If a trial ends before you buy, QuickPick goes back to its factory beats, kits and names. Nothing you made is deleted: your songs, kits, presets, edited combinations and button names are kept, and they come back the moment you buy or restore.

## Build your own song

QuickPick is only a starting point. In the full app you are not limited to those ten beats and ten kits. You can build a new arrangement -- or start from a blank timeline -- and drag Pattern Blocks onto the song.

Once you've heard QuickPick and pressed **Full App**, try this:

1. Open the three-dot menu, open the **Song** group, and choose **New**. A dialog titled **New Song?** appears. It says you are starting an empty song, and that only unsaved changes to the current song are lost. Press **New**.
2. Open the **Songs** page. The timeline lanes are empty. Across them you'll see the hint **Drag a section from below onto a lane**. Below the lanes (or nearby, depending on the device) is the **Pattern Pool**: one column per player, with phrases you can drag in. After New Song, the pool starts on the **Blank 120** style, which is a silent style for building from nothing.
3. In Player 1's column, pick a style you want to play -- **Basic Beat 120** is a good first try. (In the pool, style folders may show a tempo in the name.)
4. Drag an **Intro**, then a **Verse**, a **Chorus**, another **Verse**, and a **Bridge** onto Player 1's lane. The first Pattern Block on an empty lane starts at bar 1 and can set the tempo from that style. After that, a Block lands where you drop it. Gaps are allowed; a gap is silence for that player.
5. Press **Play** and listen. Tap a phrase tab to jump to a section.
6. Turn on **Post-Fill** on the Verse (the bottom-right corner of the Block) and listen to the fill into the next section.
7. Change one Block's energy and hear how the same notes feel different.
8. From the three-dot menu, open the **Song** group and use **Save As…** to put the song into a bank slot and give it a name.

You can also skip New Song and keep building on the QuickPick pattern: go to the Songs page and drag more sections onto Player 1, or onto Players 2 through 4, which start empty. Your changes save themselves to that combination, and QuickPick plays your version from then on.

**For any other song, Save is what makes an edit permanent.** If you only leave the page or switch songs without saving, you can lose the work you just did.

When you want a quick thrill, play the same arrangement at **Chilled**, then at **Energetic**, using the energy row.

On a Mac or iPad you drag with the mouse or trackpad (or a finger on iPad). On iPhone, press and drag. An upright iPhone shows a timeline per player; in compact landscape you'll use the P1–P4 launcher.

You'll find the rest of the arranger — Block corners, lifts, banks, launching sections live — in [Songs: Arranging](06-songs.md).

---

[Previous: Getting Started and Getting Sound](02-getting-started.md) · [Index](index.md) · [Next: Players](04-players.md)
