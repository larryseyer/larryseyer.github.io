---
title: "Saving and Backups"
summary: "Save versus Save As, banks, import and export."
---

## Save is what makes an edit permanent

This is the rule to remember. You can do a lot of work in a Song, in the Block Editor, or on a kit, and still lose it if you never save. The one exception is the QuickPick bank: edits to a QuickPick pattern save themselves (see [Every combination is its own pattern](03-quick-pick-and-first-groove.md#every-combination-is-its-own-pattern)).

- **Save** writes the current item, and only appears on things you created.
- **Save As…** makes a new named copy and is how you put a song into a bank slot.
- **Done** in the Block Editor keeps edits in the Song, but the Song still needs Save to make them permanent.
- **Cancel** backs out of the editor copy.

Names have to be unique, and the app applies Title Case. File pickers reopen at the folder you last used.

::: iphone
On iPhone, the song block replaces the stepper in portrait. Hold the song name to rename it in place.
:::

## Banks and slots

Songs are stored in banks of slots 0–99. Use Save As to write into a slot. Lock a slot if you don't want it overwritten or deleted. With **Show QuickPick at startup** off, the standalone app reopens the last slot at startup; with it on (the default), it opens on QuickPick.

There's more on stepping, finding, and building a set list in [Songs: Arranging](06-songs.md).

## Import, export and a full backup

The three-dot menu's **Import** and **Export** windows are grouped:

- **Backup (Everything)** — a `.drums-backup`
- **Project** — Song, Program Change This Bank / All Banks, Timeline
- **Sounds** — Player, Kit, Pattern, MIDI File
- **Mixing** — mixer, channel, EQ, compressor, reverb, delay
- **Utility** — Energy, App Settings, Keyboard Shortcuts
- **Audio**

If a **Backup (Everything)** can't be written (the place you chose is read-only or full, or goes away part way), the Export window stays open on the parts list and says **The backup was not saved. Check that the place you chose can be written to and has room, then try again.** A cancelled export isn't a failure.

You can Add To, Merge or **Replace**. **Back up before any Replace, and before Reset to Factory Defaults.** Reset offers Back Up & Reset; use it. Always back up first.

You can open a file straight into Import by double-clicking it on a Mac, or by opening it from the Files app on iPhone or iPad.

What actually travels:

- A shared preset or backup carries **settings, never sample recordings**. The library itself is already in the app.
- Imported **UserPatterns** travel only with the export that includes them. A Song file does not automatically bring every dependency with it.
- Missing content shows a labelled placeholder. Re-import the missing piece to recover it.
- A **Backup (Everything)** includes QuickPick's settings and its edited patterns in the QuickPick bank. Edited patterns and your own button names come back during the trial or with the Full Unlock; without it, QuickPick stays factory and keeps them for when you unlock.

The AUv3 can't present file pickers, so do file import and export from the standalone app. On iOS, you'll use Files and the share sheet. You can move a backup to another device with AirDrop or Files.

::: mac
![Export window open on Backup (Everything), showing the parts list](images/s22-export-backup-everything.png "Backup (Everything) with the parts list ticked, and Choose destination at the bottom.")
:::

::: iphone
![Export window on an iPhone, open on Backup (Everything), showing the parts list](images/s40-iphone-export-backup.png "Backup (Everything) on iPhone, with the parts list ticked and Choose destination at the bottom.")
:::

## Settings that stay on the machine

App Settings has its own presets (for example Stage and Studio). Some settings live on the device and are not inside a Song: audio device, a lot of MIDI and sync setup, accessibility, and so on. Export App Settings if you want those on another machine.

The Mac App Store version keeps its library in the storage area it shares with its plug-in, so it has no Local Storage Folder setting. Window Layout presets are Mac only. Haptics and shake-to-undo are iOS only.

If you ever need to start clean, use Reset to Factory Defaults — and take the backup it offers before you confirm.

---

[Previous: Keyboard Shortcuts](14-keyboard-shortcuts.md) · [Index](index.md) · [Next: Good to Know](16-known-gaps.md)
