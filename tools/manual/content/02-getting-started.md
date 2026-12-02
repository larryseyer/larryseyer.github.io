---
title: "Getting Started and Getting Sound"
summary: "First launch, the top bar, and a No sound? checklist."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

## First launch

On a fresh launch of the **standalone** app you'll see a short splash, then **Quick Pick**. That's the first screen on purpose: you can be hearing drums in a few seconds, before you learn the rest of the app.

You'll see **Beats** on one side and **Drum Kits** on the other (those are sound presets). A fresh installation highlights **Pretty Shuffle** and **Dry**. Tap a beat and a kit to hear that pairing. **Pretty Shuffle** with **Dry** is the example I'll use in later chapters. Quick Pick is always free, and next time it reopens on the beat and kit you last chose.

When you're ready for the full app, press the **Full App** button at the top right of Quick Pick. In this beta it reads **Full version** underneath, because a TestFlight copy counts as the full version. You'll land on the **Players** page, and you can edit whatever you choose from there -- players, the song, kits, the mixer, or a new song of your own. If you chose the default pairing, the song is named **Pretty Shuffle**. You are not limited to the Quick Pick list.

Next time you open the standalone app, Quick Pick appears again as long as **Show Quick Pick at startup** is on -- that's the default. Testers can turn it off. Open the three-dot menu, choose **App Settings**, and in the **Quick Pick** section switch off **Show Quick Pick at startup**. After that, the app opens on the last song instead of Quick Pick. Quick Pick stays in the three-dot menu, and you can turn the switch back on at any time.

You can also reopen Quick Pick from the three-dot menu, or with the Q key if you have a keyboard and you're using the default Larry Seyer Drums key scheme. **Tab** switches between Quick Pick and the full app.

A new plug-in in a Mac host opens on Quick Pick too, while **Show Quick Pick at startup** is on, and a saved project reopens in Quick Pick or the full app, the way it was saved. The compact AUv3 window on iPhone and iPad *is* a Quick Pick view, with **Open full Larry Seyer Drums** to attach the app -- that's covered in [Using the Plug-in in a Host](12-using-the-plugin.md).

::: mac
![Quick Pick with Pretty Shuffle and Dry selected, and the Full App button at the top right](images/s02-quick-pick.png "Quick Pick with Pretty Shuffle and Dry selected. The Full App button at the top right reads Full version in this beta.")
:::

::: iphone
![Quick Pick on an iPhone in portrait, with Pretty Shuffle and Dry selected side by side](images/s23-iphone-quick-pick.png "iPhone portrait Quick Pick: beats on the left, kits on the right, Pretty Shuffle and Dry selected, and the Full App button at the top right.")
:::


## The top bar

The top bar is the same idea on every device, with a slightly tighter layout on an upright iPhone.

Here's what you'll use all the time:

- **Play / Stop** and the **DSP load meter** beside it. The meter climbs from green toward red as the device works harder, and it flashes red after a dropout. On iPhone and iPad, watch this when you add effects. See [iPhone and iPad](13-iphone-and-ipad.md).
- The **MORPH** chip. It only reports the state of a feature called Morph: On, Off or Building. It isn't the place you turn Morph on and off. That lives in App Settings, and in the [Sounds](09-sounds.md) chapter.
- **Tempo**, from 30 to 300 BPM, with a lock and a source tag such as INT. A closed lock means the app is following a clock (for example Ableton Link or a host). An open lock means you own the tempo.
- The play position as **bar.beat**, and the beat progress bar for the selected player's pattern.
- The **master meter**. Tap it to switch between dB and LUFS. Tap the spectrum to open the full-screen master.
- The inbound **MIDI** light, which flashes when notes or controls are arriving.
- The **current song** readout, shown as bank:slot and name, with the song stepper.

The four **page tabs** — Players, Songs, Sounds, Mixer — sit in this area, along with the **phrase tabs** (five song sections at a time). Tap a phrase tab to jump. A beat arc on the playing tab shows you where you are.

The **energy row** sits with the players: Asleep, Chilled, Relaxed, Normal, Alert, Excited, Energetic. That's a later chapter. You can already tap it and hear the groove change.

::: iphone
On an upright iPhone the top bar is tighter. You still get Play, the DSP meter with the MIDI light, tempo plus the lock, the song block and the spectrum. There is no MORPH chip or master meter in that compact bar, and you'll see a compact position and clock line instead. In landscape it becomes a slim bar.

![Upright iPhone top bar showing Play, the DSP meter, tempo with the lock, a compact position and clock line, the Pretty Shuffle song readout and the four page tabs](images/s05-iphone-top-bar.png "Upright iPhone top bar: Play, DSP meter, 120 locked to INT, compact 1.3 · INT line, Pretty Shuffle in the song readout, and page tabs. There is no MORPH chip or master meter.")
:::

::: mac
![Mac top bar showing Play, the MORPH chip, tempo with the lock, the DSP load meter, the Pretty Shuffle song readout and the four page tabs](images/s03-top-bar-mac.png "Mac top bar in portrait: Play, MORPH, tempo locked to INT, DSP load, Pretty Shuffle in the song readout, and page tabs")

The iPad top bar matches that Mac screenshot.
:::

## The three-dot menu

The full app's three-dot menu sits at the right end of the page tabs, after Players, Songs, Sounds and Mixer, and before the phrase tabs. It is the front door for almost everything that isn't on the page in front of you: About Larry Seyer Drums, Quick Pick, App Settings, Keyboard Shortcuts, Online Manual, Video Tutorials and Submit Bug Report, then Import / Export, the **Song** group with your banks (the **Quick Pick** bank is last), and the preset groups: Pattern, Sound Presets, Sound Kits, Mixer Presets, Channel Presets and App Settings Presets. A search box at the top finds any row.

Quick Pick has its own shorter three-dot menu, described in [Quick Pick and Your First Groove](03-quick-pick-and-first-groove.md#quick-picks-three-dot-menu).

The menu opens on the group for the page you're on. A command that doesn't apply is left out, not greyed off. **Save** appears only on items you created yourself. **Save As** is how you make your own copy.

I'll come back to saving in [Saving and Backups](15-saving-and-backups.md). The short version is: **Save is what makes an edit permanent.**

## Getting sound the first time

In the standalone app, sound should come out of the device's default output. If you need to pick a different interface, open the three-dot menu → **App Settings** → **Audio**.

- **Output Device** can be set to System Default, which follows the computer's output, or to a specific interface.
- Set the sample rate and buffer size to something your device is happy with. On iPhone and iPad, buffer size is 128 to 1024.
- **Test Output** is there if you want a quick confirmation that audio is reaching the device.

If you're inside a host, the host owns the audio device. There is no audio-device page in the plug-in. Make sure the host track is enabled and its output is going somewhere you can hear.

## No sound? checklist

Work down this list, in order. It solves almost every silent first launch.

1. **Is the transport playing?** Press Play. If you're in a host, press Play in the host — the plug-in follows the host by default.
2. **Is there something to play?** On the Songs page, a player only makes sound from the arrangement when a Pattern Block covers the playhead. An empty New Song is silent until you place a Block or send it notes from outside. Quick Pick always has a beat ready.
3. **Is the player switched on?** On the card, tap the player number to turn it on if it's off. A slash on the badge means that player is off.
4. **Are the MIDI channel and Input Layout right?** If you're sending notes from pads, an e-kit or a host, the player has to be listening on that channel, and **MIDI Input Layout** (in App Settings, and next to Record in the Block Editor) has to match what you're sending: GM, EX or E-Kit. A fresh install starts on GM. If nothing is arriving, check the inbound MIDI light in the top bar.
5. **Is something muted or soloed?** Check Mute and Solo on the player card, mute on a Block, and Mute or Solo on mixer strips. If any strip is soloed, the others are dimmed.
6. **Where is the output going?** In the standalone app, confirm the audio device. In a host, confirm the track output and, if you turned on multi-out, that those extra outputs are actually enabled in the host and routed to something you can hear. See [Using the Plug-in in a Host](12-using-the-plugin.md).

If it's still silent after that, send me a report with your device, system version, and whether you were in the standalone app or a host. [How to Report Problems](17-how-to-report-problems.md) lists what to include.

---

[Previous: Welcome](01-welcome.md) · [Index](index.md) · [Next: Quick Pick and Your First Groove](03-quick-pick-and-first-groove.md)
