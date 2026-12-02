---
title: "Sounds and a Feature Called Morph"
summary: "Sound Presets, Sound Kit, the Drum Element editor, and Morph."
---

> Temporary quick-start for TestFlight testers until the tutorial videos are ready.

> **The Sounds page is new in this build.** It was rebuilt into three layers: Sound Presets, Sound Kit and the Drum Element editor. Some of the synth kits are still waiting on my ear. If the screen in front of you looks different from this chapter, the screen is right — please tell me, and use what you see.

## Three layers

The **Sounds** page works on the selected player, in three layers:

1. **Sound Presets** — the list of every Sound Preset. This is where the page opens.
2. **Sound Kit** — press **Edit** to choose, build and shape the kit of the preset that player is playing. The header reads **Sound Kit**.
3. **The Drum Element editor** — the full editor for one sound in that kit.

**Each layer saves only its own thing.** Save on Sound Presets writes a Sound Preset. **Save Kit** on the Sound Kit page writes a kit and changes no preset. **Save Element…** in the Drum Element editor writes a drum element and changes no kit or preset.

The transport and the Players / Songs / Sounds / Mixer tabs stay on screen on every layer, so you can play while you work. When you come back to the Sounds tab you return to the layer you left, unless that player's preset changed in the meantime. Tapping **Sounds** while you're already on it always goes back to Sound Presets.

Kits are built by swapping sounds from the supplied library. Larry Seyer Drums does not import your audio samples. The one exception is the click, which can load an audio file. A shared kit, Sound Preset or drum element carries settings, not the sample recordings themselves.

## Sound Presets {#player-presets}

The header shows the player's badge, **Sound Presets**, and a grey line naming what that player is playing, such as **Player 1 · Dry**. A yellow **EDITED** chip appears while that preset holds changes you haven't saved into it. The buttons are **New**, **Save** (only on a preset of your own), **Save As…** and **Edit**.

Under the header are the chips **All · Stick · Mallet · Rod · Combo · Synths · Yours** and a **Search presets** box. The chips only narrow the list; they never load anything. Type in the search box to list every preset with that text in its name. An **×** on the right clears the search.

The list is grouped Stick, Mallet, Rod, Combo, Synths and Yours, with A to Z letter rows under each. Tap a letter to open it. The list opens on the preset the player is playing, with its letter open and a checkmark on its row. **Yours** holds the presets you saved yourself.

- **Tap a row** to load that preset onto the selected player. Loading a preset is one Undo step, and it brings back that preset's own saved mix.
- **If the player's preset has unsaved edits**, a pick that would replace it asks first, with **Save Changes to …?** and the buttons **Don't Save**, **Cancel** and **Save** (or **Save As…** on a factory preset).
- **Unsaved Edits:** when a song, Program Change, Quick Pick, MIDI or OSC replaces a preset with unsaved changes, those changes are set aside as that player's **Unsaved Edits** row, at the top of **Yours**. Tap it to get the changes back, or use its own **Save As…**. Each copy of Larry Seyer Drums keeps its own Unsaved Edits, so two plug-ins in one host never share them. If they can't be written, the save capsule turns red and says *Not saved: the Unsaved Edits could not be written*.
- **Press and hold** one of your own rows (right-click on a Mac) for **Rename…** and **Delete…**.
- The strip at the foot holds **Also Load Master Fader, Effects and Trim**, the same switch as in the Player Card's menu.

A locked player changes nothing here.

::: mac
![Sound Presets list on Player 1, with Dry highlighted under Stick, the filter chips and the search box](images/s47-sounds-player-presets.png "Sound Presets on Player 1. Dry (Dry Cleaner Stick) is highlighted under Stick, with the All to Yours chips and Search presets above.")
:::

::: iphone
![Sound Presets list on an iPhone in portrait, with Dry highlighted under Stick](images/s48-iphone-sounds-player-presets.png "Sound Presets on iPhone: the header takes two rows, the search box has its own row and the chips scroll sideways.")
:::

On an iPhone held sideways, the Sounds tab opens on Sound Presets in its wide form.

## Sound Kit {#the-drumkit-editor}

Press **Edit** on Sound Presets. On a Mac or iPad the Sound Kit page is one screen: the header reads **Sound Kit**, then the striker tabs, the kit picker, the pads and the controls. On a phone it is two screens: the **pads screen**, and a **controls screen** for the selected pad, which the gear opens. **‹ Kit** returns to the pads, and **‹ Presets** goes back up to Sound Presets.

The header reads **Sound Kit**, with **Kit of …** under it on one line, naming the preset the kit belongs to; a long name shrinks to fit. The kit's own name is in the kit picker under the striker tabs. The header doesn't rename the kit -- **Save Kit As…** saves it under a new name. Every change is heard at once and marks the preset **EDITED**. On a phone, the pads screen gives the pads as much room as it can.

- The tabs are **Stick**, **Rod**, **Mallet**, **Synths** and **Combo**. “Combo” means a kit that mixes strikers, or mixes sampled and synthesized sounds. Each striker remembers the sampled kit the player last had under it, however the kit got there, so a tap on the striker the player is already on keeps the kit it's playing.
- The kit picker steps through kits with **‹ ›**, or tap the name for a chooser split into **Factory Kits** and **User Kits**, with A to Z letters.
- While a kit loads, you'll see “Loading kit…”.
- The pads are a 6×6 grid. Tap a pad to hear it and select it. The pads light up as the pattern plays.

**Save Kit** writes over a kit of your own. **Save Kit As…** always asks for a name. A factory kit offers **Save Kit As…** only. Both save the kit file only; the preset keeps its EDITED mark until you save the preset on Sound Presets.

A good listen: put Pretty Shuffle on a Stick kit, then a Rod kit, then a Mallet kit.

::: mac
![Sound Kit page on Dry Cleaner Stick, Kit of Dry, with the Stick tab, the 6×6 pads and the TUNE controls for the kick](images/s16-sounds-page-stick-kit.png "The Sound Kit page on a Mac or iPad: the header reads Sound Kit, with Dry Cleaner Stick, Kit of Dry, the Stick tab, the 36 pads, and the TUNE controls for the kick underneath.")
:::

::: iphone
![Sound Kit pads screen on an iPhone in portrait, Dry Cleaner Stick, Stick tab](images/s33-iphone-sounds-page.png "The Sound Kit pads screen on iPhone: ‹ Presets, Dry Cleaner Stick, Save Kit As…, the striker tabs, the gear and the 36 pads.")
:::

## Shaping a sound: SOUND and TUNE

Under the pads (on a phone, on the controls screen) are two views for the selected pad.

**SOUND** chooses what the pad plays. The source buttons are **Synth**, **Stick**, **Mallet**, **Rod** and **Combo**. Tap a sound to put it on the pad. On iPad and Mac you can also drag a sound onto a pad; on iPhone, tap. A snare brings its rim shots and crushes with it; the side-stick is separate. You can mix sources in one kit, such as a synth kick under sampled drums.

**My Elements:** when you have saved drum elements for that kind of drum, they lead the SOUND list under **My Elements**, with the library under **Library**.

**TUNE** has six controls: Pitch, Volume, Attack, Decay, Sustain and Release.

A small, useful test: tune the Pretty Shuffle snare down a semitone and shorten its decay.

## The Drum Element editor

Every sound in the SOUND list has a **☰** handle. Tap it to open the **Drum Element editor**, the full editor for that one sound. Its header has **‹ Kit**, the pad's name with the sound's name under it, and **Save Element…** and **Load Element…**. **‹ Kit** goes back with your edits intact.

- A **recorded sound** opens the sample editor: a waveform, then Tune, Volume, Pan, Attack, Hold, Decay, Sustain, Release and the **Output Bus**. On an iPhone, when space is tight, the waveform shrinks and the controls page with **◀ / ▶** arrows, keeping the Pitch, Level and Amp Envelope groups together. **Output Bus** stays in its own row below them.
- A **synthesized sound** opens the voice editor: buttons 1 to 9 pick the synth machine, pictures of the envelope and pitch sweep redraw as you adjust, and the controls are grouped. A voice with many controls spreads them over pages.

A **drum element** is one drum's sound saved on its own, so you can put it on another kit. It holds the sound and every setting in this editor, across that drum's articulations, but never audio and never the output channel. **Save Element…** asks for a name. **Load Element…** lists only the elements saved from that kind of drum, such as **Snare Elements** on a snare. The four toms share one list, and so do the two crashes.

The kit is still saved with **Save Kit** on the Sound Kit page.

::: mac
![Drum Element editor on the kick, with the waveform, Tune, Volume, Pan, the amp envelope and the Output Bus](images/s15-sounds-kit-editor.png "The Drum Element editor on the kick of Dry Cleaner Stick: Save Element… and Load Element… at the top right, the waveform, and every shaping control down to the Output Bus.")
:::

::: iphone
![Drum Element editor on an iPhone in portrait, on the kick](images/s34-iphone-kit-editor.png "The Drum Element editor on iPhone: ‹ Kit, Kick, Save Element… and Load Element…, then the waveform and the controls.")
:::

## A feature called Morph

A feature called Morph blends neighboring recordings so no two hits sound exactly alike. It works in two directions at once: across velocities, from soft to hard, and, on the snare, across its eight playing zones, from a rimshot on one side through the center to a rimshot on the other side.

The **MORPH** chip in the top bar only reports the state: On, Off or Building. Tap it to see which drums are morphing. You don't switch Morph from the chip.

The controls live in **App Settings → Morph**, with four modes:

- **Automatic** (recommended). It turns itself off when the machine doesn't have room.
- **Always On**
- **Always Off**
- **Random**

There's a drums checklist by group: Snare and toms, Hi-hat, Cymbals. The kick always plays plain samples. **Strike Lean** is either “Vary each hit” or “Exact recordings.”

After you change kits you may see “Building the morph for the new kit.”

What actually morphs depends on the device. Computers morph snare, side-stick, toms, hi-hat and cymbals. iPhone and iPad morph snare, side-stick and toms. An upright iPhone hides the MORPH chip; Morph still runs from App Settings.

A clear test: a snare roll with Morph off, then on.

::: mac
![App Settings Morph section with Automatic selected and the drums checklist visible](images/s17-app-settings-morph.png "Morph Mode is Automatic (recommended). The kick always plays its plain samples.")
:::

::: iphone
![App Settings Morph section on an iPhone with Automatic selected and the drums checklist visible](images/s35-iphone-app-settings-morph.png "Morph Mode is Automatic (recommended). The kick always plays its plain samples.")
:::

## The synth machines

The Synths tab has machines 1 through 9 (S1–S9 on a narrow phone). One tap loads a whole machine kit. You can also build a hybrid kit, for example a synth kick under sampled drums.

Synth 1 through Synth 8 were reworked in this build to sound much closer to the classic drum machines they recreate. The older Synth Classic kits are retired: a song or Sound Preset saved on one now loads the Default kit, which plays the same sounds. A hi-hat or cymbal pad's Synth list shows each machine once, and Synth 9 has no synthesized hi-hats or cymbals.

The synth kits are still waiting on my listening pass. If a synth kit sounds wrong, it may already be on my list — but I still want the report, especially if it misbehaves, not just if it doesn't sound like a record yet.

---

[Previous: Bringing in Grooves](08-bringing-in-grooves.md) · [Index](index.md) · [Next: Mixer and Effects](10-mixer-and-effects.md)
