---
title: "Welcome"
summary: "What Larry Seyer Drums is, and what this beta includes."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

## Thank you for testing

I'm Larry Seyer. Thank you for trying Larry Seyer Drums while it is still a beta.

This guide is a stand-in while I make the tutorial videos. It is meant to get you playing quickly, show you where the main features live, and warn you about a few things that are unfinished in this build. It is not the finished teaching series. The first [tutorial videos](#tutorial-videos) are up now, and when the series is finished it will be the standard way people learn the app.

This guide matches version **0.98.25**. The last number goes up with each bug-fix build, so About may show 0.98.25 or a later 0.98.x.

If something in here doesn't match what you see on screen, trust the app in front of you and [tell me](17-how-to-report-problems.md).

Please send feedback by Tuesday, December 15.

## Tutorial videos

The tutorial videos have started. There is one series for Mac and iPad, and one for iPhone. The **iPhone / Mac & iPad** switch picks which one you see here, the same way it picks the pictures. New videos are added to the playlist as I finish them.

{{tutorial-videos}}

## New in 0.98.25

Version 0.98.25 has a lot of new features and fixes. The builds numbered 0.98.19 through 0.98.24 were my own test builds and never went to TestFlight, so everything from them is in 0.98.25. The chapters in this guide already describe the new behaviour. The highlights:

- **Quick Pick has a Fill button.** Tap it for a fill on every player. Double-tap it, or press and hold it, for a drum solo. It's in the iPhone and iPad plug-in window too. See [Quick Pick](03-quick-pick-and-first-groove.md#the-fill-button).
- **New names.** Quick Pick's kit list is headed **Drum Kits**. The footer shows the beat's name in sand and the kit's name in teal. Song sections on the timeline are **Pattern Blocks** (**Blocks** for short), the Songs page has a **Pattern Pool** title, the player card's read-out says **Pattern**, presets are **Sound Presets**, and the kit page header reads **Sound Kit**.
- **Tab** switches between Quick Pick and the full app. While the Block Editor is open, Tab still hides and shows it. See [Keyboard Shortcuts](14-keyboard-shortcuts.md).
- **Video Tutorials** is a new row under **Online Manual** in both three-dot menus.
- **Choosing a kit in Quick Pick is one Undo step.** One Undo puts everything back the way it was.
- **The Mixer shows which player you're working on**: a heading in the player's colour, such as **Player 2 Mixer**, with a large player number. The banner is shorter, and a return you put on the main pair yourself stays there. See [Mixer and Effects](10-mixer-and-effects.md).
- **SeyerComp:** moving Input moves Output the other way by the same amount, so the level stays steady.
- **On a Mac, each plug-in remembers its own Routing Mode** with the host project, and a new plug-in starts in **Auto**. See [Using the Plug-in in a Host](12-using-the-plugin.md#stereo-and-multi-out).
- **MIDI import keeps your played timing.** With Quantize off, no note moves. MIDI recordings also line up more closely with what you played. See [Bringing in Grooves](08-bringing-in-grooves.md).
- **Program Change after Full App** still loads from the bank you were on, not the Quick Pick bank. See [Tempo, Sync and MIDI](11-tempo-sync-and-midi.md#controlling-the-app-from-midi).
- **Unsaved Edits** belong to each copy of the app or plug-in. If they can't be written, the save capsule turns red and tells you.
- **A failed backup now says so** in the Export window.
- **iPhone layouts:** the Sound Kit pads get more room, the Drum Element sample editor pages its controls and keeps **Output Bus** in view, and a sideways Quick Pick keeps clear of the camera and never cuts a name short.
- **Fixes**, among many others: Player 2 named or played the wrong kit; the Keyboard Shortcuts window didn't always close with Esc; an idle window kept redrawing and using the processor; older EQ files loaded no bands.

## What Larry Seyer Drums is

Larry Seyer Drums is a complete drum instrument — I call it The Drum DAW — built around real drumming.

You can run up to four players at once. Each player has its own kit, its own part, and its own mix, and they all share one transport. You can write and arrange a song inside the app, play the sounds live from pads or an e-kit, or load the app as a plug-in inside a host and let that host run the session.

The sounds come from the complete Larry Seyer Acoustic Drum Library. Pat Mastelotto played the drums, and I recorded them. A feature called Morph blends neighboring recordings so no two hits sound exactly alike.

“Seyer” is pronounced *Sire*.

::: mac
![Players page with Pretty Shuffle playing on Player 1, energy row and top bar visible](images/s01-players-page-pretty-shuffle.png "Player 1 on Pretty Shuffle, Dry Cleaner Stick, energy Normal, transport playing")
:::

::: iphone
![Players page in iPhone portrait, with Pretty Shuffle on Player 1](images/s24-iphone-players-portrait.png "iPhone portrait layout: compact top bar, energy row, and a 2×2 player grid. Player 1 is on Pretty Shuffle with Dry Cleaner Stick, energy Normal, pattern Verse.")
:::


## What's in this beta

This TestFlight build is **fully unlocked**. A TestFlight copy counts as the full version, so the **Full App** button reads **Full version** and you won't be asked to start a trial, buy anything or unlock anything. That's deliberate, so you can test the whole app. All four players and all patterns are available -- nothing in the pattern library or on the player cards is locked, limited or held back for testers.

You can use:

- the standalone app on Mac, iPad and iPhone
- the AUv3 plug-in that comes with that app, inside a compatible host

The full sound library is already in the app. Nothing else downloads later, and it plays offline.

Windows and Linux versions come later. They are not part of this beta.

## What's not in this beta

A short list, so you don't go looking for something that isn't here yet:

- VST3 and CLAP versions are not in this TestFlight build; they are planned for later. The Mac App Store release includes the AUv3 plug-in that runs on both iOS and Mac. This beta is the standalone app plus AUv3.
- There is no trial or purchase to test. The app has those screens, but a TestFlight copy already counts as the full version, so you won't see them.
- Kit Packs are planned for summer 2027. They are not available yet.
- The Sounds page is newly rebuilt and may still change. The [Sounds](09-sounds.md) chapter is written from the current app.
- A few other unfinished items are collected in [Known Gaps in This Beta](16-known-gaps.md).

## How the app is organized

Larry Seyer Drums has two views: **Quick Pick** and the **full app**.

When you open the standalone app, a short splash is followed by **Quick Pick**. That is the first screen on purpose, and it is always free. You see a list of **Beats**, a list of **Drum Kits** (those are sound presets), and the header: **Quick Pick**, **FREE TO PLAY** under it, the **Full App** button at the top right and Quick Pick's own three-dot menu. The line at the bottom shows the beat and kit you have selected, joined with a plus sign, with a **Fill** button at its right end.

A fresh installation highlights **Pretty Shuffle** and **Dry** (the dry sound preset). Beats and Drum Kits are separate choices. Change one and the other stays put, so any of the 10 beats works with any of the 10 kits, for 100 combinations. You can tap any beat and any kit and hear that pairing. Quick Pick remembers the last pair you chose and the tempo you played it at.

Quick Pick's beats and kits are fixed choices. **Full App** leaves Quick Pick and takes you to the **Players** page, where you can edit whatever you want. In the full app you assign patterns and sound presets yourself, and you build songs by dragging Pattern Blocks onto the timeline. You are not limited to the ten Quick Pick beats. See [Quick Pick and Your First Groove](03-quick-pick-and-first-groove.md).

Four main pages sit along the top of the full app: **Players**, **Songs**, **Sounds** and **Mixer**.

- **Players** is the front of the instrument: four cards, energy, and the transport.
- **Songs** is where you arrange a groove on a timeline by placing Pattern Blocks (phrases) on each player's lane.
- **Sounds** is where you choose Sound Presets, and under them the kits and their sounds.
- **Mixer** is the console and the effects.

The Block Editor opens from a song's Pattern Block when you want to change the notes themselves.

A new plug-in in a host opens on Quick Pick too, as long as **Show Quick Pick at startup** is on, and a saved host project reopens the way it was saved. The compact AUv3 window on iPhone and iPad is a Quick Pick view of its own, described in [Using the Plug-in in a Host](12-using-the-plugin.md).

App Settings, keyboard shortcuts, import and export, and a way back to Quick Pick, all live in the full app's **three-dot menu**. It sits at the right end of the row of page tabs, after Players, Songs, Sounds and Mixer, and before the phrase tabs.

## If you only have a few minutes

1. Open the standalone app. After the splash, Quick Pick appears with **Pretty Shuffle** and **Dry** already highlighted. Listen to that pairing, or tap another beat and kit if you want.
2. Press **Full App** at the top right. You'll land on the Players page, with that groove as a song you can already edit (named **Pretty Shuffle** if you chose the default pair).
3. If you hear nothing, use the [“No sound?” checklist](02-getting-started.md#no-sound-checklist).
4. When you're ready to build something of your own, go to [Your first groove](03-quick-pick-and-first-groove.md#build-your-own-song) and drag Pattern Blocks onto the timeline. You are not limited to what Quick Pick offers.

Then come back and read whatever chapter matches what you want to try next.

---

[Index](index.md) · [Next: Getting Started and Getting Sound](02-getting-started.md)
