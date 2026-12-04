// Prints every Larry Seyer Drums keyboard shortcut, in every scheme, as JSON, by calling the
// app's own header-only catalogue (seyer-plugin/keys/KeyBindingCatalog.h), so the
// reference page can never drift from what the app does.
//
//   clang++ -std=c++20 -I <app-src>/seyer-plugin/keys dump_keys.cpp -o dump_keys
//
// build_reference_pages.py compiles and runs this against a git commit of the app
// (read-only: `git show <ref>:src/seyer-plugin/keys/KeyBindingCatalog.h`).
#include "KeyBindingCatalog.h"
#include <cstdio>
#include <string>
#include <vector>

using namespace seyer::keys;

static std::string q(const char* s) {
    std::string o = "\"";
    for (; s && *s; ++s) {
        if (*s == '"' || *s == '\\') o += '\\';
        o += *s;
    }
    return o + "\"";
}

static void chordList(const char* scheme, const Action& a, bool ctrlIsCommand) {
    std::vector<std::string> out;
    effectiveChords(scheme, a, nullptr, out, ctrlIsCommand);
    std::printf("[");
    for (size_t i = 0; i < out.size(); ++i) std::printf("%s%s", i ? "," : "", q(out[i].c_str()).c_str());
    std::printf("]");
}

int main() {
    std::printf("{\n  \"schemes\": [");
    for (int i = 0; i < kSchemeCount; ++i)
        std::printf("%s{\"name\":%s,\"line\":%s}", i ? "," : "", q(kSchemeNames[i]).c_str(),
                    q(kSchemeLines[i].appleText).c_str());
    std::printf("],\n  \"actions\": [\n");
    for (int i = 0; i < kActionCount; ++i) {
        const Action& a = kActions[i];
        const char* ctx = a.context == Context::Global ? "global" : a.context == Context::Song ? "song" : "pattern";
        std::printf("    {\"id\":%s,\"category\":%s,\"name\":%s,\"context\":\"%s\",\"keys\":{", q(a.id).c_str(),
                    q(a.category).c_str(), q(a.displayName).c_str(), ctx);
        for (int s = 0; s < kSchemeCount; ++s) {
            std::printf("%s%s:", s ? "," : "", q(kSchemeNames[s]).c_str());
            chordList(kSchemeNames[s], a, false);
        }
        std::printf("}}%s\n", i + 1 < kActionCount ? "," : "");
    }
    std::printf("  ],\n  \"fixed\": [");
    for (int i = 0; i < kFixedGestureCount; ++i)
        std::printf("%s{\"id\":%s,\"after\":%s,\"name\":%s,\"text\":%s}", i ? "," : "", q(kFixedGestures[i].id).c_str(),
                    q(kFixedGestures[i].after).c_str(), q(kFixedGestures[i].displayName).c_str(),
                    q(kFixedGestures[i].appleText).c_str());
    std::printf("]\n}\n");
    return 0;
}
