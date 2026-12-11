# Gauge & Matter Laboratory · 010y integration

Base: `codex/clear-onyx-cmmm-signal-aperture-010x`, commit `0e2af1b5693ef4c653c99a2b5f2d503b9a654d82`.

Add the independent `models/view/clear-onyx-cmmm-axial-puncture-v0.6.2.html` page and `programs/gauge-matter-laboratory-v0.6.2/` source/test directory. Version the combined laboratory as `models/view/clear-onyx-gauge-laboratory-v0.6.2.html`, preserving v0.6.0, v0.6.1, and all four preexisting embedded study readers. In `ClearOnyxStudyRegistry` replace **only** the `cmmm-smoothcompletion` study's `srcdoc` with the byte-matching v0.6.2 standalone HTML; retain `iframe sandbox="allow-scripts allow-downloads"` for that entry and `allow-scripts` for the original study entries. Keep the selection value `study:cmmm-smoothcompletion` and adapt its signal metadata to the seven-by-four axial retinal carrier. Update the study selector label and footer version, leaving field solvers intact.

Do not retune the homepage, the production selector, or the main site's copy. Deploy only after an independent versioned QA decision.
