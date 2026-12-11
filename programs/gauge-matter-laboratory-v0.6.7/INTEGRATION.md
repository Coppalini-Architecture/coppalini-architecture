# Gauge & Matter Laboratory integration · 010ad / v0.6.7

**Target:** new candidate path `models/view/clear-onyx-gauge-laboratory-v0.6.7.html`; standalone `models/view/clear-onyx-cmmm-retinal-hemisphere-v0.6.7.html`. Preserve the existing `study:cmmm-smoothcompletion` selector value and the original four study readers and field engines.

Replace the single `cmmm-smoothcompletion` object in `ClearOnyxStudyRegistry` with the new standalone HTML string (JSON-escaped, with `<` escaped to `\\u003c` for the outer script). Update the option title, declared signal scope, and versioned footer. The new source seed `<select>` uses the same `source-input` ID and retains the existing source receipt action. Keep sandbox permissions `allow-scripts allow-downloads` for the CMMM iframe and `allow-scripts` for other studies.

**Verification:** browser test in a sandboxed iframe, core suites including `test_core_010ad.cjs`, full source checksum, exact standalone/embedded byte match. All public website navigation, homepage copy, live v0.5.9 laboratory, and original candidate branches stay unchanged.
