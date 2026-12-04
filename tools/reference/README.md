# Keyboard Shortcuts and MIDI reference pages

`build_reference_pages.py` generates two pages from the **committed** code of the
Larry Seyer Drums app (read-only; nothing in the app repo is modified and its
working tree is never read):

- `pages/projects/larry-seyer-drums-keyboard-shortcuts.html`: every key binding in every scheme
  (the Larry Seyer Drums scheme and DAW 1 to DAW 6).
- `pages/projects/larry-seyer-drums-midi.html`: channels, the GM, EX and E-Kit note maps,
  every user-facing CC, Program Change and Bank Select, MIDI Learn, MIDI Clock and SPP,
  MIDI out and MIDI file export.

Both are generated files. Do not edit them by hand.

    python3 tools/reference/build_reference_pages.py                 # app HEAD, write both pages
    python3 tools/reference/build_reference_pages.py --check         # report only
    python3 tools/reference/build_reference_pages.py --ref <sha>     # a specific app commit
    python3 tools/reference/build_reference_pages.py --app <path>    # another app checkout

The app repo defaults to `/Users/larryseyer/AudioDevelopment/LarrySeyerDrums`
(or `$LSD_APP_REPO`). Needs `git`, `tar`, a C++20 compiler (`/usr/bin/clang++`, or `$CXX`) and
Python 3. The commit read is written into each page's GENERATED comment.

## Where the data comes from

| Data | How it is read |
|---|---|
| Key bindings, schemes, fixed gestures | `dump_keys.cpp` is compiled against the app's own `KeyBindingCatalog.h` and prints JSON (Mac, iPad and iPhone spelling). |
| GM, EX and E-Kit note maps, EX to GM export map | `dump_note_maps.cpp` is compiled against the app's `translateLiveNote`, `GmToEx.h`, `ExToGm.h` and `EXMIDIRowMap.h`. |
| CC numbers, channel and Quick Pick defaults, trigger rule, clock constants, reserved CCs | Regular expressions over the app headers (`MidiCCMap.h`, `SystemSettings.h`, `QuickPickCatalog.h`, `QuickPickPairs.h`, `TriggerCcEdge.h`, `MidiClockOutEdge.h`, `MixerFaderCcMap.h`). |
| Wording | `key_descriptions.json` (one line per action id) and `midi_reference.json` (CC names and text, GM names, withheld CCs, source checks). |

## What stops the build

The build exits 1 and writes nothing when:

- an action id has no entry in `key_descriptions.json`, or the file describes an id the app no longer has;
- a CC constant in `MidiCCMap.h` is in neither `ccs` nor `withheld` in `midi_reference.json`, or an entry names a constant that is gone;
- a `source_checks` pattern no longer matches the app source (a behavior the page states has changed, for example the tempo CC range);
- the Bank Select default, input layout default or Quick Pick bank changed from what the wording assumes;
- a new key category appears, or a fixed gesture anchors to a missing action;
- a banned word (the hashed list in `tools/osc/osc_descriptions.json`; `iPad` and `iPhone` are allowed on these two pages only), a price, a straight apostrophe or the word OTTO appears in the page.

## Keeping the pages in sync

Run the generator after the app changes, review `git diff`, and commit the two pages. New actions
and new CCs show up as build failures until they have wording, which is the point.
Both pages are listed in `sitemap.xml`; bump their `lastmod` when they change.

## Leaving things out on purpose

Version 1.0 is Drums mode only. The pages leave out other-mode notes (EX notes 100 to 121) and CCs that
are defined in the app but do nothing, and say so. The reasons live in `midi_reference.json` under `withheld`.
