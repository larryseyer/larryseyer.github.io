---
title: "Keyboard Shortcuts"
summary: "The essentials, including an external keyboard on iPhone and iPad."
---

## Opening the shortcuts window

Open **Keyboard Shortcuts** from the three-dot menu, or press **K**. The window is grouped and searchable. It is its own window, not a page inside App Settings. It closes with its Close button, a tap outside it, or Esc -- even while the search field has the keyboard.

You can choose a scheme (the Larry Seyer Drums scheme, or DAW 1 through DAW 6), rebind a key, reset shortcuts, and import or export a shortcut set. Every keyboard shortcut can be changed. A shortcut set you exported from an earlier build still imports.

The same keys work on a Mac, in a plug-in (once the plug-in window has keyboard focus), and on an iPhone or iPad with a hardware keyboard. Menu rows show their shortcut only while a keyboard is connected.

In an iOS host, the AUv3 window is QuickPick and the host normally keeps the keyboard, so learn and use shortcuts in the full app.

::: mac
![Keyboard Shortcuts window open on the Larry Seyer Drums scheme, with the search field and transport and song keys visible](images/s20-keyboard-shortcuts.png "The Keyboard Shortcuts window on the Larry Seyer Drums scheme, with Search and the transport and song keys visible.")
:::

::: iphone
![Keyboard Shortcuts window on an iPhone, on the Larry Seyer Drums scheme, with the search field and transport keys visible](images/s38-iphone-keyboard-shortcuts.png "Keyboard Shortcuts on iPhone, for use with a hardware keyboard: the Larry Seyer Drums scheme, Search, and the transport and edit keys.")
:::

## The essentials

These are from the default **Larry Seyer Drums** scheme:

| Key | What it does |
|---|---|
| Space | Play / Stop |
| Command+S | Save |
| Command+Shift+S | Save As (this is Command+Option+S in the DAW 1 scheme) |
| Option+S | Split (this is S in the DAW 1 scheme) |
| Command+G | Combine |
| Command+I | Insert Measures |
| Command+A | Select All Blocks |
| Command+C, Command+V, Command+D | Copy the selected Block, paste it at the edit cursor, duplicate it |
| Command+R | Rename the selected Block |
| Command+L | Insert a lift at the edit cursor (**[** and **]** jump to the previous and next lift) |
| 1–7 | Set the selected Block's energy |
| L, P, F | Loop, Pre-Fill, Post-Fill |
| Tab | Switch between QuickPick and the full app (while the Block Editor is closed) |
| Tab | Hide or show the Block Editor (while it is open) |
| M | Mixer |
| Q | QuickPick |
| Command+Shift+M | QuickPick MIDI Learn Mode, on or off |
| Home / End | Jump in the timeline |
| Command+P | Block Editor |
| Command+F | Find Song (Mac and iPad) |

Tab in a name or search box does what that field does. The DAW schemes move the QuickPick / Full App key off bare Tab.

## QuickPick keys

In the default **Larry Seyer Drums** scheme:

| Key | What it does |
|---|---|
| Q | Open QuickPick from the full app |
| Tab | Switch between QuickPick and the full app (in QuickPick, the same as pressing **Full App**) |
| Command+Shift+M | Turn QuickPick's MIDI Learn mode on or off; from the full app, opens QuickPick with the mode on |
| Delete | In MIDI Learn mode, clear the selected button's control (Backspace or Delete off Apple) |
| Esc | End MIDI Learn mode |
| Command+S | Save the QuickPick song that plays to its own place, with no window |
| Space | Play / Stop, also in MIDI Learn mode |
| Command+, | App Settings |
| Command+Option+A | About Larry Seyer Drums |

Delete and Esc in MIDI Learn mode are fixed: Keyboard Shortcuts lists them under **QuickPick MIDI Learn Mode** in the App group, marked **Fixed**. The MIDI Learn mode key is different in each DAW scheme:

| Scheme | QuickPick | QuickPick / Full App | QuickPick MIDI Learn Mode |
|---|---|---|---|
| Larry Seyer Drums | Q | Tab | Command+Shift+M |
| DAW 1 | Q | Ctrl+Shift+Tab | Command+Shift+L |
| DAW 2 | Option+Q | Ctrl+Command+Shift+Tab | Command+Option+Shift+K |
| DAW 3 | Option+Q | Ctrl+Tab | Command+Shift+M |
| DAW 4 | Shift+Q | Ctrl+Tab | Command+L |
| DAW 5 | Shift+Q | Ctrl+Tab | Command+M |
| DAW 6 | Option+Shift+Q | Shift+Tab | Command+Option+M |

Off Apple, Command reads Ctrl and Option reads Alt. Without a keyboard, use the **MIDI Learn** button in QuickPick's header, and double-tap the page tab you're on to go back to QuickPick.

Command+Shift+S is Save As in the default scheme. If you've switched to DAW 1, that scheme moves Save As to Command+Option+S, because S on its own is Split.

Click in a plug-in window before you type, and check whether the host has a “send all keys to the plug-in” option.

## Every shortcut in every scheme

The table above is only the essentials. The [Keyboard Shortcuts reference](/pages/projects/larry-seyer-drums-keyboard-shortcuts.html) lists every action with its key in the Larry Seyer Drums scheme and in DAW 1 through DAW 6, side by side. Every one of them can be rebound.

## iPhone and iPad with an external keyboard

A USB or Bluetooth keyboard on iPhone or iPad uses the same catalog and the same handlers as the Mac. Held keys (for example Solo In Front) work. Function keys F1–F12 are accepted when the keyboard actually sends them.

A few things work differently on iPhone and iPad:

- **Shift+number chords** (for example Command+Option+Shift+1–7, the preset Save As keys) are matched through the **US** number row. On another keyboard layout they may not fire.
- **Function-key chords** (F3, F9, F10, Shift+F3, Command+F3) need a keyboard that sends function keys. Many iPad and iPhone keyboards have no function row.
- **Chords iOS keeps for itself** never reach the app. The default scheme avoids them. Two alternate-scheme keys collide: Command+Shift+Tab (DAW 1's second Block Editor key, which is the app switcher on iPad) and Command+Option+D (DAW 6 Ripple Delete, which is the iPad Dock).
- Some keyboards have no **Escape** key. Escape closes what's in front; use the iPadOS substitute on the device if your keyboard doesn't have one.

If a shortcut that should work doesn't, [let me know](17-how-to-report-problems.md) with the keyboard model and layout, the device, and the scheme you were on.

---

[Previous: iPhone and iPad](13-iphone-and-ipad.md) · [Index](index.md) · [Next: Saving and Backups](15-saving-and-backups.md)
