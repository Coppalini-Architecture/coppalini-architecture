# Gauge & Matter Laboratory integration · 010x

Replace only the `cmmm-smoothcompletion` study value in the staged lab's `ClearOnyxStudyRegistry`. The new `srcdoc` is the byte-complete self-contained file `clear-onyx-cmmm-signal-aperture-v0.6.1.html`, escaped as a JSON string (including `\u003c` for `<` to protect the outer `<script>`). Retain all four original study entries, all live gauge/matter engines, and the existing `study:cmmm-smoothcompletion` selector value.

Update its title to `CMMM · Signal Frame Aperture · π ⇄ Π`, its carrier description to the typed 8D spectral input / fixed Π coframe, and its scope to the finite, source-owned field-contract boundary. Keep the sandbox privileges exactly `allow-scripts allow-downloads` for this one study, `allow-scripts` for the other studies. When the study is selected, the lab's existing `renderSignalFrame()` should show the embedded study's declared signal fields; no outer control signal is inferred.

Publish as a new **candidate** path `models/view/clear-onyx-gauge-laboratory-v0.6.1.html`, alongside the old v0.6.0 page and the independent `models/view/clear-onyx-cmmm-signal-aperture-v0.6.1.html`. Leave production `site-r57`, homepage and current library selectors untouched until review.
