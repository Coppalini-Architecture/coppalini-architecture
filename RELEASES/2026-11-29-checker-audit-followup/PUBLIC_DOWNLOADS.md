# Public-download verification

Date: 29 November 2026. Checker source:
`7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.

Fresh downloads from [Zenodo record 24658632](https://zenodo.org/records/24658632)
and [eulershiddenl.ink](https://eulershiddenl.ink/theory-of-everything/)
match the published SHA-256 values.

| Read | Result |
|---|---|
| Zenodo record | All nine files downloaded; all byte counts and md5 values match the record API |
| `sha256sum -c ZENODO_SHA256SUMS` | Eight payload entries OK; exit 0 |
| Corresponding website payloads | Seven of seven available payloads match the same manifest |
| Checker bundle, both hosts | `21e00200fa5f2dd58a8a8ca782180aa04762855d22d4e82eecaaa12f15b05725` |
| Checker archive, both hosts | `cc2620c4636d18e876ee69a5ef18488c4f357a0cc996a821a9843bad3bd445b9` |
| Sample Lean source response | HTTP 200; `text/plain; charset=utf-8` |

The nine-file Zenodo record consists of eight payloads and the checksum
manifest. The manifest's observed SHA-256 is
`6ecf04fb24deda2b0eb99306ae0692951888f21460513cc09deb9c57cc0732fa`.

The release-surface ZIP and `ZENODO_SHA256SUMS` are Zenodo-hosted packaging.
They are absent from the website tree at
`a8eea0e2957b094907a83d65329fcbe0fd04ecf9`. The website serves the other seven
payloads. Its paper manifest is named `SHA256SUMS` at its public address and
was saved as `PAPER_SHA256SUMS` for the common comparison. The full-manifest
website check reports the absent ZIP; the declared seven-file subset passes.
The transcript retains both results. No hash mismatch was found.

The source response was observed on
[`RootFieldLift011a.lean`](https://eulershiddenl.ink/proofs/checker/sources/RootFieldLift011a.lean)
at 18:09:37 UTC on 29 November 2026. Its 12,459 bytes hash to
`74f272efe5507678e3463672d2c5fd71a15002f63c0f3b4cfa5dc8ff9e15947c`.

## Retained evidence

- [`download-hash-receipt.json`](download-hash-receipt.json): exact download
  URLs, timestamps, byte counts, full hashes, advertised checksums, and results.
  SHA-256: `395c70f22013881ffe493acd4b43e3ed723c9ee1ed459175cb332d1464579556`.
- [`sha256sum-check.log`](sha256sum-check.log): command output and exit codes.
  SHA-256: `36abf798119f3dfea0e7b5c8e6c6bf9edaf2b5a332f7cee914b9dc999fbc358c`.
- [`source-content-type-receipt.json`](source-content-type-receipt.json): the
  observed source response.
- [`ZENODO_SHA256SUMS`](ZENODO_SHA256SUMS): the downloaded original manifest.

These observations close the original HANDLE's public-download rehash item
and its sample-source Content-Type observation. They retain the original
paper, checker archive, bundle, and source identities.
