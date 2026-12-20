---
title: "Good to Know"
summary: "What is in version 1.0, how the trial works, and things that can look like problems but are how it works."
---

## What's in version 1.0

- The standalone app on Mac, iPad and iPhone, from the App Store and the Mac App Store.
- The **AUv3** plug-in inside the app. On the Apple stores there are no VST3 or CLAP plug-ins.
- **QuickPick**, free forever, with ten beats and ten sounds, and the full app through the 14-day trial and the Full Unlock.
- The **Full Unlock** includes all 161 factory sound presets: 152 acoustic and 9 synth, built on 152 acoustic drum kits. The ten QuickPick sounds are free for everyone and are separate from the 161.
- **DrumKit Packs** each add ten new sound presets. They are sold separately, to free QuickPick users and Full Unlock owners alike, and are not part of the 161 factory sound presets included with the Full Unlock. DrumKit Packs are planned; none is on sale yet.
- **Marked section** in audio export needs export-region markers, which come in a later update.
- **MIDI Learn** works on mixer faders and on QuickPick's buttons. There is no global MIDI bindings pane.

## The trial and the Full Unlock

- The **14-day trial** starts the first time you press **Full App**, not when you install the app. The 14 days keep counting whether or not the app is open.
- The trial is once per Apple ID. It is the same trial on every device signed in to that Apple ID, and reinstalling the app doesn't start it over.
- The **Full Unlock** is one purchase. It covers iPhone, iPad and Mac on the same Apple ID. On another device, or after a reinstall, use **Restore Purchases** (in QuickPick's three-dot menu, or App Settings → **About** → **Store**).
- A Mac that has never been online since the app was installed shows **Checking purchase** on the Full App button. Connect to the internet once, then tap **Retry**. QuickPick plays as usual while you wait.
- If a trial ends while the app is open, nothing closes; the change applies the next time it opens.
- **Nothing is deleted when a trial ends.** Your songs, kits, presets, patterns, edited QuickPick patterns and button names stay on the device, and open again the moment you buy or restore. Until then, only QuickPick plays.
- A plug-in never starts the trial or takes a purchase itself. It brings the app forward to do it.

## Things that can look like problems, but are how it works {#things-that-can-look-like-bugs-but-are-how-it-works}

- **Save is what makes an edit permanent**, except in QuickPick, where edits save themselves. Done in an editor is not the same as Save.
- **Gaps on a lane are legal** and play silence for that player.
- **Factory Asleep** is silent, so it plays no fill. The name itself is not a mute; an edited level can change that.
- **Lock** freezes Sound Preset, kit, energy, pattern and swing, and it disables the card's volume and Fill gestures. Mute and Solo stay live, and a MIDI Fill still works.
- **A Sound Preset leaves Energy alone.** It restores sound and mix only.
- **QuickPick never changes the tempo** when you choose a beat or kit. Every combination plays at the QuickPick tempo; **Full App** plays the song's own tempo.
- **A QuickPick choice while playing waits for the bar line** (with Recall Mode on Next Bar, the default). The button flashes until then.
- **A `*` in the QuickPick footer** means the pattern playing differs from what is saved for that combination, for example after a kit change from MIDI. Choose the combination again to clear it.
- **QuickPick notes on the wrong channel do nothing.** QuickPick listens only on the QuickPick Channel, 9 by default, and so do learned controls.
- **A Program Change after Full App** loads from the bank you were on, not from QuickPick. Bank Select 126 with a Program Change chooses that QuickPick pattern.
- **Ableton Link** shares tempo and phase. Start/stop sync is a separate option.
- **Output names** in a host are defaults, not fixed destinations. On a multi-out route the reverb and delay returns go to their own separate outputs.
- **Auto routing in the iPhone and iPad AUv3** keeps the mix on the main stereo pair. Use **Force Multi-Out**, then reload the plug-in. On a Mac, each plug-in instance keeps its own Routing Mode and a new one starts in **Auto**. See [Using the Plug-in in a Host](12-using-the-plugin.md#stereo-and-multi-out).
- **Per-drum multi-out** sums all four players' kicks on one pair, and it bypasses player-bus and master processing.
- **Summed stems need not equal the master mix**, because the master has its own processing. The click is never exported.
- **The player MODE button** shows DRUMS and does nothing when tapped. Drums is the only mode in version 1.0.
- **3D Morph** (three-dimensional morph) is controlled in App Settings, not from the 3D MORPH chip. The chip only reports its state, such as ON, OFF or BUILDING. The kick does not morph.
- **Device power messages** on iPhone and iPad (“Not enough power,” “Simple Comp is running…”) are the device's effect budget, not a fault. See [iPhone and iPad](13-iphone-and-ipad.md).

---

[Previous: Saving and Backups](15-saving-and-backups.md) · [Index](index.md) · [Next: Getting Help](17-how-to-report-problems.md)
