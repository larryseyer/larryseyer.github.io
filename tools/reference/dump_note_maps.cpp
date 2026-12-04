// Prints the Larry Seyer Drums MIDI note maps as JSON, by calling the app's own
// header-only code, so the reference page can never drift from the app.
//
//   clang++ -std=c++20 -I <app-headers>/src/seyer-core/include dump_note_maps.cpp -o dump_note_maps
//
// build_reference_pages.py compiles and runs this against the headers of a
// git commit of the app (read-only: `git archive` of src/seyer-core/include).
#include <seyer/library/EXMIDIRowMap.h>
#include <seyer/library/ExToGm.h>
#include <seyer/library/GmToEx.h>
#include <seyer/record/LiveNote.h>
#include <cstdio>

using namespace seyer;

static void live(const char* name, state::InputLayout layout, bool last) {
    std::printf("    \"%s\": [", name);
    for (int note = 0; note < 128; ++note) {
        const auto a = record::translateLiveNote(layout, note, 100, 0, 0);
        const auto b = record::translateLiveNote(layout, note, 50, 0, 0);
        const char* kind = a.kind == record::LiveNote::Kind::Hit ? "hit"
                         : a.kind == record::LiveNote::Kind::HatKeySwitch ? "keyswitch" : "drop";
        // modSim follows velocity (snare and tom strike position) when it changes with it.
        const bool velocityDriven = a.kind == record::LiveNote::Kind::Hit && a.modSim != b.modSim;
        std::printf("%s{\"note\":%d,\"kind\":\"%s\",\"ex\":%d,\"hat_key_switch\":%d,\"velocity_modsim\":%s,\"modsim\":%d}",
                    note ? "," : "", note, kind, a.exNote, a.hatIndex, velocityDriven ? "true" : "false",
                    velocityDriven ? 0 : a.modSim);
    }
    std::printf("]%s\n", last ? "" : ",");
}

int main() {
    std::printf("{\n  \"ex_rows\": [");
    bool first = true;
    for (std::size_t i = 0; i < library::kEXMIDIAllRowsCount; ++i) {
        const auto& r = library::kEXMIDIAllRows[i];
        std::printf("%s{\"note\":%d,\"label\":\"%s\",\"drums\":%s}", first ? "" : ",", r.midiNote, r.label,
                    r.mode == presets::PlayerMode::Drums ? "true" : "false");
        first = false;
    }
    std::printf("],\n  \"live\": {\n");
    live("gm", state::InputLayout::GeneralMidi, false);
    live("ex", state::InputLayout::SeyerEx, false);
    live("ekit", state::InputLayout::EKit, true);
    std::printf("  },\n  \"ex_to_gm\": [");
    for (int ex = 0; ex < 128; ++ex)
        std::printf("%s%d", ex ? "," : "", static_cast<int>(library::exNoteToGmDrum(static_cast<uint8_t>(ex))));
    std::printf("]\n}\n");
    return 0;
}
