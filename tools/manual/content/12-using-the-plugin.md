---
title: "Using the Plug-in in a Host"
summary: "The AUv3 plug-in, stereo versus multi-out, and how to work in a host."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

## What this beta gives you

In this TestFlight build, the plug-in is the **AUv3** that comes with the app.

- On Mac, hosts see the AUv3 after you have opened the app once.
- On iPhone and iPad, the same app is both the standalone instrument and the AUv3.

VST3 and CLAP versions are **not** in this TestFlight build; they are planned for later. The Mac App Store release includes the AUv3 plug-in that runs on both iOS and Mac. If your usual host is expecting VST3 or CLAP, use a host that loads AUv3, or use the standalone app.

Hosts list the plug-in as an instrument. Some hosts file Audio Units under the maker name **Automagic Art** (that's my company name). Look for Larry Seyer Drums there.

## What changes inside a host

On a Mac, a new plug-in opens on **Quick Pick** while **Show Quick Pick at startup** is on, the same as the app. Press **Full App** for the full app: the top bar, all four pages, and the transport. Each plug-in remembers whether it was in Quick Pick or the full app, and a saved project reopens that way. A fresh plug-in with no song saved in the project plays the Quick Pick pair you last chose, so it makes sound right away.

A trial or purchase asked for in a plug-in opens in the app. (In this beta a TestFlight copy already counts as the full version, so you shouldn't need either.)

A few things are different inside a host:

- The **host owns the audio device and MIDI routing**, so there is no audio-device page and no “Larry Seyer Drums IN/OUT” ports.
- There's a fifth clock source, **HOST**. Host Sync is the default in a plug-in: play, stop, position and tempo all come from the host. The sync source belongs to the device, not the project, so each plug-in instance opens on the source you last chose in a plug-in.
- Keyboard shortcuts work once you click in the plug-in window. Some hosts need their “send all keys to the plug-in” option turned on.
- There are no host automation lanes, by design. Control the app from MIDI on a track instead (fills, lifts, mute/solo, Program Change, and MIDI Learn on mixer faders).

**Saving:** Larry Seyer Drums remembers your songs, and your recording program remembers which song. The project stores the song's bank and slot, plus a safety copy. Larry Seyer Drums' own **Save** is still what makes an edit permanent. A new instance starts from the shared working session. Each plug-in instance keeps its own Unsaved Edits, and the host project brings them back when it opens.

Some hosts run plug-ins in a sandbox. In those hosts, Larry Seyer Drums keeps its own working session. Songs, kits and presets are shared as normal.

## Three ways to work

You can use as much or as little of the app's own song side as you want.

**1. As a drum sound module.** Your host's MIDI plays Larry Seyer Drums' kits.

- Start a **New Song** with no Pattern Blocks. With no Block, the app plays nothing on its own.
- Set **MIDI Input Layout** to GM (or EX, if that's what you're sending). Check it; older settings may still open on EX.
- Each player listens on its own channel (Player 1 on 1 through Player 4 on 4 by default), so four tracks can play four kits.
- The control channel and the Program Change channel (both 16 by default) never play drums.

**2. Using Larry Seyer Drums' own Songs, following the host.**

- Leave Host Sync on. Blocks, energy, fills and lifts play in time with the host, from any bar, at the host's tempo.

**3. Both.** Larry Seyer Drums writes the part, and the host keeps it — by recording the plug-in's MIDI output, or by exporting or dragging a MIDI file onto a track, then playing that track back as a sound module. Set Input Layout to match the file: EX for EX, GM for GM.

You can also mix the ways: for example, a Pretty Shuffle song on Player 1, with extra crash accents coming from a MIDI track on the same channel.

A simple worked example: draw a short two-bar groove in the host (kick, snare, hats, a crash, a small tom fill), play it through Player 1 in stereo, then set up multi-out and listen to the drums on separate tracks.

## Stereo and multi-out

A plug-in does not invent outputs. The host learns the output list when it loads the plug-in, and it enables the pairs it will actually read. You turn on more outputs **in the host**, which then prepares the plug-in again.

Once those pairs are enabled:

- **Auto** follows the host's own choice of a stereo or multi-output instrument in desktop plug-in formats. The AUv3 in this beta doesn't get that choice from the host, so **Auto stays on the main stereo pair in the AUv3**. For separate outputs in this beta, use **Force Multi-Out**.
- **Force Multi-Out** uses every output the host has enabled.
- **Force Stereo** is always the main pair.

### On a Mac plug-in

**Force Multi-Out** and **Force Stereo** take effect right away in a running plug-in, with no reload and no rescan.

**On a Mac, Routing Mode belongs to each plug-in instance** and is saved with the host project. A new instance always starts in **Auto**, so a Force Multi-Out you chose in one project doesn't follow you into the next one. A project saved with an earlier build opens on the mode it used then. When you open App Settings in a plug-in, Routing Mode shows that instance's mode, with a line under it giving the channel count and the routing in use now.

**Rescan Outputs** is a standalone-app button. It asks the audio device again.

### On iPhone and iPad

On the iPhone and iPad AUv3, **Force Multi-Out** and **Force Stereo** take effect right away too.

On iPhone and iPad, Routing Mode is one setting for the device, and stereo is the default. Some hosts can route the extra outputs; others stay stereo only.

Output names in the host are defaults, not fixed destinations. Drum strips default to their own pair. On a multi-out route, **each player's reverb and delay returns go to their own separate outputs** in the host. Returns you assign yourself are saved with the song. Force Stereo still carries the complete mix. All four players' kicks sum on one pair, so per-drum multi-out does not, by itself, give each player its own kick track.

On a per-drum route, each strip's own processing is included, and the player volume is applied, but the sound **bypasses the player bus and master processing**.

::: mac
![App Settings Outputs section, showing Routing Mode, active output pairs and Rescan Outputs](images/s21-app-settings-outputs.png "Routing Mode is Auto (Recommended) in this picture, with Rescan Outputs underneath. Force Multi-Out is the other choice in that same Routing Mode menu.")
:::

::: iphone
![App Settings Outputs section on an iPhone, showing Routing Mode, active output pairs and Rescan Outputs](images/s39-iphone-app-settings-outputs.png "Routing Mode is Auto (Recommended) in this picture, with Rescan Outputs underneath, in iPhone portrait.")
:::

>

## The AUv3 on iPhone and iPad

The compact window below is what you get on iPhone and iPad.

Load Larry Seyer Drums as an instrument in your host, such as a music-making app, a mixing app or a looper. After an install, reload the host slot: switch away, let it load, then switch back.

The plug-in window itself is **Quick Pick** — the twenty buttons under the headings **Beats** and **Drum Kits**, sized to the host's window, with more of them fitting when the device is held sideways — plus a **Fill** button and **Open full Larry Seyer Drums**. There is no Play button in that window. The host's transport runs it, with Host Sync by default.

The **Fill** button works like the one in Quick Pick: tap it for a fill on every player that is on; double-tap it or press and hold it for a drum solo; tap again to end the solo. It stays free.

There are no **Playing** words, because the host runs the transport. **Loading**, **Editing** and any warning show only while they apply, then go away. In a short, wide window the headings, the Fill button and **Open full Larry Seyer Drums** share one header row, with Fill at the right end of the Beats area, clear of the iPhone camera.

**Open full Larry Seyer Drums** attaches the app to the playing AUv3, and the app shows “Editing in host” with the bank and slot. If that doesn't appear, there's a “Tap to edit in Larry Seyer Drums” notification, or you can open the app by hand when notifications are off. Show yourself the way back to the host before you're in the middle of a session. If the plug-in holds only a beat or only a kit choice, the app fills in the other half with its own remembered choice.

Saving: the host's Save also writes the current Song into its bank slot, with three exceptions. After a Quick Pick choice it writes nothing until a slot is loaded or saved again; a **locked** slot is left alone; and a song that never came from a slot (unslotted) writes nothing.

The AUv3 can't present file pickers, so import and export of files happen in the standalone app.

The AUv3 shares the device with the host and any other plug-ins, and it makes the same power check as the app. Extra SeyerComps may fall back to Simple Comp, and tape and extra reverbs may be held back. Keep effects light on iPhone. The Quick Pick plug-in window has no load meter, so use the host's CPU display if it has one, or open the full app and watch the meter there.

Attached editing and recording on iOS are still being retested. If “Open full Larry Seyer Drums” or recording into a Block while attached misbehaves, that's a high-value report.

---

[Previous: Tempo, Sync and MIDI](11-tempo-sync-and-midi.md) · [Index](index.md) · [Next: iPhone and iPad](13-iphone-and-ipad.md)
