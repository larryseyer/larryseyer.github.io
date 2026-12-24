import re, io, os, sys
os.chdir('/Users/larryseyer/larryseyer.github.io/tools/manual/content')
def img(src, alt, cap):
    return '![%s](images/%s "%s")' % (alt, src, cap)
PAIRS = {
 '04-players.md': [
  ('s07-player-card-level-meter.png', img('s28-iphone-player-card.png', 'Player 1 card on an iPhone in portrait, with the level meter along the right edge', 'Tap the level meter to select a player. Player 1 is on the Dry preset with Dry Cleaner Stick, energy Normal, pill Verse.')),
  ('s08-player-preset-accordion.png', img('s29-iphone-player-preset-menu.png', 'Player Preset menu open on Player 1 on an iPhone', 'The Player Preset menu on iPhone, with Also Load Master Fader, Effects and Trim ticked and the Default, Stick, Mallet, Rod, Combo and Synths groups.')),
 ],
 '05-energy.md': [
  ('s04-energy-row-normal-pretty-shuffle.png', img('s27-iphone-energy-row.png', 'Energy row on an iPhone in portrait with Normal lit, Pretty Shuffle playing, and no player selected', 'Normal is lit on the energy row, with no player selected, so the row is acting on the whole Pretty Shuffle song.')),
  ('s09-energy-editor-excited-drums.png', img('s30-iphone-energy-editor.png', 'Energy Profile editor on an iPhone, open on Excited with the Drums section visible', 'The Energy Profile editor on Excited for all players, Drums section open, Pretty Shuffle in the song readout.')),
 ],
 '06-songs.md': [
  ('s13-pill-corners.png', img('s31-iphone-pill-corners.png', 'Close-up of a Verse pill on an iPhone, with the four corner controls visible', 'A Verse pill on P1 in iPhone portrait. The corners are the bar count and Loop at the top, Pre-Fill and Post-Fill at the bottom.')),
 ],
 '07-pattern-editor.md': [
  ('s14-pattern-editor-verse.png', img('s32-iphone-pattern-editor.png', 'Pattern Editor on an iPhone in portrait, open on the Pretty Shuffle Verse with the velocity lane visible', 'Pretty Shuffle Verse in the Pattern Editor on iPhone: Kick, Snare and Closed Hat rows, with the velocity lane underneath.')),
 ],
 '09-sounds.md': [
  ('s16-sounds-page-stick-kit.png', img('s33-iphone-sounds-page.png', 'Sounds page on an iPhone in portrait, Stick tab, Dry Cleaner Stick, pads lit while Pretty Shuffle plays', 'Stick tab, Dry Cleaner Stick, pads lighting while Pretty Shuffle plays.')),
  ('s17-app-settings-morph.png', img('s35-iphone-app-settings-morph.png', 'App Settings Morph section on an iPhone with Automatic selected and the drums checklist visible', 'Morph Mode is Automatic (recommended). The kick always plays its plain samples.')),
  ('s15-sounds-kit-editor.png', img('s34-iphone-kit-editor.png', 'Kit editor Tune view on an iPhone, Dry Cleaner Stick, with Pitch, Volume, Attack, Decay, Sustain and Release', 'The TUNE inspector on Kick, Dry Cleaner Stick, in iPhone portrait.')),
 ],
 '10-mixer-and-effects.md': [
  ('s18-mixer-eq-or-comp.png', img('s36-iphone-mixer.png', 'Mixer on an iPhone in portrait with Player 1 Kick selected, Pan/Width open and meters live', 'Player 1 · Kick on iPhone, meters moving while Pretty Shuffle plays. The open tab is Pan/Width; Sends, EQ, CMP and Level sit beside it.')),
 ],
 '11-tempo-sync-and-midi.md': [
  ('s19-sync-source-ableton-link.png', img('s37-iphone-sync-source.png', 'Clock source menu on an iPhone, listing Internal, MIDI Clock In, MIDI Clock Out, Ableton Link and SMPTE', 'The same clock source menu on iPhone. Internal is selected in this picture.')),
 ],
 '12-using-the-plugin.md': [
  ('s21-app-settings-outputs.png', img('s39-iphone-app-settings-outputs.png', 'App Settings Outputs section on an iPhone, showing Routing Mode, active output pairs and Rescan Outputs', 'Routing Mode is Auto (Recommended) in this picture, with Rescan Outputs underneath, in iPhone portrait.')),
 ],
 '14-keyboard-shortcuts.md': [
  ('s20-keyboard-shortcuts.png', img('s38-iphone-keyboard-shortcuts.png', 'Keyboard Shortcuts window on an iPhone, on the Larry Seyer Drums scheme, with the search field and transport keys visible', 'Keyboard Shortcuts on iPhone, for use with a hardware keyboard: the Larry Seyer Drums scheme, Search, and the transport and edit keys.')),
 ],
 '15-saving-and-backups.md': [
  ('s22-export-backup-everything.png', img('s40-iphone-export-backup.png', 'Export window on an iPhone, open on Backup (Everything), showing the parts list', 'Backup (Everything) on iPhone, with the parts list ticked and Choose destination at the bottom.')),
 ],
}
for fn, pairs in PAIRS.items():
    text = open(fn, encoding='utf-8').read()
    for mac_src, iph_line in pairs:
        lines = text.split('\n')
        idx = [i for i, l in enumerate(lines) if '(images/%s' % mac_src in l]
        assert len(idx) == 1, (fn, mac_src, idx)
        i = idx[0]
        # must not already be inside a device block
        before = [l.strip() for l in lines[:i]]
        opens = sum(1 for l in before if re.match(r'^:::\s*(iphone|mac)$', l)); closes = sum(1 for l in before if l == ':::')
        assert opens == closes, (fn, mac_src, 'already in block')
        lines[i:i+1] = ['::: mac', lines[i], ':::', '', '::: iphone', iph_line, ':::']
        text = '\n'.join(lines)
    open(fn, 'w', encoding='utf-8').write(text)
    print('paired', fn, len(pairs))
