---
title: "Getting Started and Getting Sound"
summary: "First launch, the top bar, and a No sound? checklist."
---

## First launch

On a fresh launch of the **standalone** app you'll see a short splash, then **QuickPick**. That's the first screen on purpose: you can be hearing drums in a few seconds, before you learn the rest of the app.

You'll see **Beats** on one side and **Drum Kits** on the other (those are Sound Presets). A fresh installation starts on **Basic** and **Dry 1**. Press Play, then tap a beat and a kit to hear that pairing. QuickPick is free forever, and next time it reopens on the beat and kit you last chose.

When you're ready for the full app, press the **Full App** button at the top right of QuickPick. The line under **Full App** says where you stand: **14-day trial** before your trial starts, the days left while it runs, **Full version** once you own the Full Unlock, or **Purchase the Full App** after a trial that ended. The first press asks **Start the 14-Day Trial?**; the 14 days start then and keep counting whether or not the app is open. You land on the **Players** page, and from there you can edit anything -- players, the song, kits, the mixer, or a new song of your own.

Next time you open the standalone app, QuickPick appears again as long as **Show QuickPick at startup** is on -- that's the default. Once you own the Full Unlock you can turn it off: open App Settings, go to **About** → **QuickPick**, and switch off **Show QuickPick at startup**. After that, the app opens on your last song instead. QuickPick stays in the three-dot menu, and you can turn the switch back on at any time. Before you own the full version, the row is greyed and stays on.

To get back to QuickPick from the full app, double-tap the page tab you're on (Players, Songs, Sounds or Mixer), or choose **QuickPick** in the three-dot menu. With a keyboard, Q opens QuickPick and **Tab** switches between QuickPick and the full app in the default Larry Seyer Drums key scheme. **Full App** brings you back to the page and player you left.

A new plug-in in a Mac host opens on QuickPick too, while **Show QuickPick at startup** is on, and a saved project reopens in QuickPick or the full app, the way it was saved. The compact AUv3 window on iPhone and iPad *is* a QuickPick view, with **Open full Larry Seyer Drums** to attach the app -- that's covered in [Using the Plug-in in a Host](12-using-the-plugin.md).

::: mac
![QuickPick with Basic and Dry 1 selected, and the Full App button at the top right](images/s02-quick-pick.png "QuickPick with Basic and Dry 1 selected. MIDI Learn and Full App are at the top right, and Snare / Side Stick and Fill are at the right end of the footer.")
:::

::: iphone
![QuickPick on an iPhone in portrait, with Basic and Dry 1 selected side by side](images/s23-iphone-quick-pick.png "iPhone portrait QuickPick: beats on the left, kits on the right, Basic and Dry 1 selected, and the Full App button at the top right.")
:::


## The top bar

The top bar is the same idea on every device, with a slightly tighter layout on an upright iPhone.

Here's what you'll use all the time:

- **Play / Stop** and the **DSP load meter** beside it. The meter climbs from green toward red as the device works harder, and it flashes red after a dropout. On iPhone and iPad, watch this when you add effects. See [iPhone and iPad](13-iphone-and-ipad.md).
- The **3D MORPH** chip. It only reports the state of 3D Morph (three-dimensional morph), such as ON, OFF or BUILDING. It isn't the place you turn 3D Morph on and off. That lives in App Settings, and in the [Sounds](09-sounds.md) chapter.
- **Tempo**, from 30 to 300 BPM, with a lock and a source tag such as INT. A closed lock means the app is following a clock (for example Ableton Link or a host). An open lock means you own the tempo.
- The play position as **bar.beat**, and the beat progress bar for the selected player's pattern.
- The **master meter**. Tap it to switch between dB and LUFS. Tap the spectrum to open the full-screen master.
- The inbound **MIDI** light, which flashes when notes or controls are arriving.
- The **current song** readout, shown as bank:slot and name, with the song stepper. Over QuickPick it shows the QuickPick place and pattern instead, for example **00 · Basic + Dry 1**, and its arrows step through the ten beats.

The four **page tabs** — Players, Songs, Sounds, Mixer — sit in this area, along with the **phrase tabs** (five song sections at a time). Tap a phrase tab to jump. A beat arc on the playing tab shows you where you are.

The **energy row** sits with the players: Asleep, Chilled, Relaxed, Normal, Alert, Excited, Energetic. That's a later chapter. You can already tap it and hear the groove change.

::: iphone
On an upright iPhone the top bar is tighter. You still get Play, the DSP meter with the MIDI light, tempo plus the lock, the song block and the spectrum. There is no 3D MORPH chip or master meter in that compact bar, and you'll see a compact position and clock line instead. In landscape it becomes a slim bar.

![Upright iPhone top bar showing Play, the DSP meter, tempo with the lock, a compact position and clock line, the song readout and the four page tabs](images/s05-iphone-top-bar.png "Upright iPhone top bar: Play, DSP meter, tempo locked to INT, a compact position and clock line, the song readout, and page tabs. There is no 3D MORPH chip or master meter.")
:::

::: mac
![Mac top bar showing Play, the 3D MORPH chip, tempo with the lock, the DSP load meter, the song readout and the four page tabs](images/s03-top-bar-mac.png "Mac top bar in portrait: Play, 3D MORPH, tempo locked to INT, DSP load, the song readout, and page tabs")

The iPad top bar matches that Mac screenshot.
:::

## The three-dot menu

The full app's three-dot menu sits at the right end of the page tabs, after Players, Songs, Sounds and Mixer, and before the phrase tabs. It is the front door for almost everything that isn't on the page in front of you: About Larry Seyer Drums, QuickPick, App Settings, Keyboard Shortcuts, Online Manual, Video Tutorials and Submit Bug Report, then Import / Export, the **Song** group with your banks (**QuickPick** is last), and the preset groups: Pattern, Sound Presets, Sound Kits, Mixer Presets, Channel Presets and App Settings Presets. A search box at the top finds any row.

QuickPick has its own shorter three-dot menu, described in [QuickPick and Your First Groove](03-quick-pick-and-first-groove.md#quick-picks-three-dot-menu).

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
2. **Is there something to play?** On the Songs page, a player only makes sound from the arrangement when a Pattern Block covers the playhead. An empty New Song is silent until you place a Block or send it notes from outside. QuickPick always has a beat ready.
3. **Is the player switched on?** On the card, tap the player number to turn it on if it's off. A slash on the badge means that player is off.
4. **Are the MIDI channel and Input Layout right?** If you're sending notes from pads, an e-kit or a host, the player has to be listening on that channel, and **MIDI Input Layout** (in App Settings, and next to Record in the Block Editor) has to match what you're sending: GM, EX or E-Kit. A fresh install starts on GM. If nothing is arriving, check the inbound MIDI light in the top bar.
5. **Is something muted or soloed?** Check Mute and Solo on the player card, mute on a Block, and Mute or Solo on mixer strips. If any strip is soloed, the others are dimmed.
6. **Where is the output going?** In the standalone app, confirm the audio device. In a host, confirm the track output and, if you turned on multi-out, that those extra outputs are actually enabled in the host and routed to something you can hear. See [Using the Plug-in in a Host](12-using-the-plugin.md).

If it's still silent after that, [Getting Help](17-how-to-report-problems.md) lists what to send me: your device, system version, and whether you were in the standalone app or a host.

---

[Previous: Welcome](01-welcome.md) · [Index](index.md) · [Next: QuickPick and Your First Groove](03-quick-pick-and-first-groove.md)
