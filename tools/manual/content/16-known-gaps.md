---
title: "Known Gaps in This Beta"
summary: "What is unfinished, provisional, or not in this build."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

This is the honest list of things I don't want you to treat as surprises or as bugs you have to rediscover. If you hit something that isn't on this list, please [report it](17-how-to-report-problems.md).

## Not in this TestFlight build

- **VST3 and CLAP** versions are not included; they are planned for later. The Mac App Store release includes the AUv3 plug-in that runs on both iOS and Mac. This beta is the standalone app on Mac, iPad and iPhone, plus the AUv3 plug-in.
- **Windows and Linux** come later.
- **Kit Packs** are planned for summer 2027 and are not available yet.
- There is **no trial or purchase** to test. The app has those screens, but a TestFlight copy counts as the full version, so the **Full App** button reads **Full version** and nothing asks you to pay. That's on purpose.
- **Sync Folder** (a shared-folder sync in App Settings → Storage) is hidden in this build.
- **“Marked section”** in audio export is not ready.
- **Sharing one song from the bank grid** is planned, not in this build.
- A fuller multi-select (Command-click toggling and keyboard cut of Blocks) is planned, not in this build.
- **MIDI Learn** is on mixer faders only. There is no global bindings pane, and you can't learn arbitrary controls yet.
- Some bigger sync ideas (a companion plug-in, bidirectional folder sync) are parked and not in this beta.

## In the build, but provisional or unfinished

- **The Sounds page is new and may change.** Sound Presets, the Sound Kit page and the Drum Element editor work, but the page is not frozen, and the synth kits are still waiting on my listening pass.
- **Auto routing in the AUv3.** The AUv3 doesn't learn the host's stereo or multi-output choice, so Auto keeps the mix on the main stereo pair. Use **Force Multi-Out** for separate outputs. On a Mac, each plug-in instance keeps its own Routing Mode and a new one starts in Auto, so choose Force Multi-Out again in each new instance that needs it. See [Using the Plug-in in a Host](12-using-the-plugin.md#stereo-and-multi-out).
- **Quantize** has new tools I'm still A/B'ing. If it feels wrong, tell me.
- **Device power budgets** on iPhone and iPad are calibrated and still marked provisional in the code. The messages and the load meter are real; the exact limits may still move.
- **Recording into a Block** from the iOS app while it is attached to an AUv3, and some attached-editing paths, are still being retested.
- **Dragging MIDI files** onto a Block row or Pattern Pool column is still being retested. Use Import → MIDI File if a drag doesn't take.
- Host-specific steps have not all been demonstrated end-to-end in every host for the finished tutorials. If a host behaves unexpectedly, that report is especially useful — please include the host name, version and plug-in format.

## Things that can look like bugs, but are how it works

- **Save is what makes an edit permanent.** Done in an editor is not the same as Save.
- **Gaps on a Block row are legal** and play silence for that player.
- **Factory Asleep** is silent, so it plays no fill. The name itself is not a mute; an edited level can change that.
- **Lock** freezes Sound Preset, kit, energy, pattern and swing, and it disables the card's volume and Fill gestures. Mute and Solo stay live, and a MIDI Fill still works.
- **A Sound Preset leaves Energy alone.** It restores sound and mix only.
- **Ableton Link** shares tempo and phase. Start/stop sync is a separate option.
- **Output names** in a host are defaults, not fixed destinations. On a multi-out route the reverb and delay returns go to their own separate outputs.
- **Per-drum multi-out** sums all four players' kicks on one pair, and it bypasses player-bus and master processing.
- **Summed stems need not equal the master mix**, because the master has its own processing. The click is never exported.
- **Quick Pick's remembered pair** is not the same thing as a Song you saved.
- **A Program Change after Full App** loads from the bank you were on, not the Quick Pick bank. Send Bank Select 126 first to call up a Quick Pick song.
- **A TestFlight copy stays the full version offline for 14 days.** The 14 days start when the App Store last confirmed that this build is a TestFlight copy. Opening the app while you're offline does not start the 14 days over on a Mac. After those 14 days, Quick Pick is still yours and still free, but the app no longer treats the copy as TestFlight. The **Full App** button no longer reads **Full version**, and tapping it asks you to start the 14-day trial, as a store copy would. To put the full version back, connect to the internet and open the standalone app — opening only the plug-in on a Mac is not enough. Once the App Store confirms the TestFlight build, the button reads **Full version** again and the 14 days start over. On iPhone and iPad, opening the standalone app can confirm the TestFlight receipt even while you're offline.
- **The player MODE button** shows DRUMS and does nothing when tapped. Drums is the only mode in version 1.0.
- A feature called **Morph** is controlled in App Settings, not from the MORPH chip. The chip only reports On, Off or Building. The kick does not morph.
- On the Sounds page, a pad labelled in a way that looks like “Chime” may not be the same thing as the Chime row. If a chime or bell comes out somewhere unexpected, tell me, and mention whether you struck a pad, played a pattern, or used Energy's Bells choice.

---

[Previous: Saving and Backups](15-saving-and-backups.md) · [Index](index.md) · [Next: How to Report Problems](17-how-to-report-problems.md)
