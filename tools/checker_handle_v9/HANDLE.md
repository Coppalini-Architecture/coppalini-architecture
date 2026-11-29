# HANDLE · The Theory of Everything v9 ↔ Lean checker v9

Date: 2026-11-29 · Pinned commit: `7737212b27eb4d1d36d2bd6644a7541a3ebe0883` · One file. Every fact below carries its own hash, URL or command; no other document is needed to inspect it.

## 0. Original release snapshot

The pinned release and its original audit disposition are retained below. Current verification receipts and their precise scope are in [§8](#8-current-receipts--29-november-2026).

- The Lean chain 010a–010u + 011a–011j is at commit `7737212b27eb…`. CI run 46281928019 (Lean 4.33.0, clean checkout) is green. Bundle, archive, receipt, CI log and all 72 sources are served at `https://eulershiddenl.ink/proofs/checker/`.
- The Theory of Everything v9 (rev c) is a separate artifact (PDF + tar) on GitHub `main`. Its Appendix A.12 pins an earlier commit, `b9e939d514a63fb021592f79a316f70cbc70ed8a`, and cites 14 Lean files. All 14 are byte-identical at `7737212b27eb…` (§4).
- An outside cold audit of the paper and the 011j packet is carried verbatim in `EXTERNAL_AUDIT_2026-11-29.md` (sha256 `8d67951e74176422fe23071dce4a9b14943f911e583a7da28e2c64a18ed8f0c7`). Its points are dispositioned in §5.
- Original outstanding verification items: kernel replay, root-usage report, and public-download rehash (§7). Their current disposition is recorded in §8.

## 1. Identifiers

| Item | Value |
|---|---|
| Repository | `https://github.com/Coppalini-Architecture/coppalini-architecture` |
| Lean source commit | `7737212b27eb4d1d36d2bd6644a7541a3ebe0883` |
| Branches at that commit | `main`, `s01-011j-corrections` |
| Toolchain | `leanprover/lean4:v4.33.0` |
| Mathlib | `db584cd6d46c92f209a44c0f1c829460d327499d` |
| CI run (Lean replay) | 46281928019 · `https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46281928019` |
| CI log sha256 | `7ea132ed31da8304459fa670d7026c47cefb4df14c0d971526e956e6990c1fdf` |
| Tracked files in archive | 427 (ledger covers 426: every tracked file except `SHA256SUMS`) |
| Tracked-file ledger sha256 | `05eb011e24d4bdd7673066fbd03cd94d2f4cb2a142ac2308de0252fb3474c09a` |
| Paper | The Theory of Everything v9, rev c, 2026-11-28 |

## 2. Direct downloads

Base: `https://eulershiddenl.ink/proofs/checker/`

### 2a. Release artifacts

| File | Bytes | SHA-256 |
|---|---|---|
| `Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.bundle` | 15419618 | `21e00200fa5f2dd58a8a8ca782180aa04762855d22d4e82eecaaa12f15b05725` |
| `Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.tar.gz` | 16200132 | `cc2620c4636d18e876ee69a5ef18488c4f357a0cc996a821a9843bad3bd445b9` |

| `receipt.json` | 12693 | `139f3ac881da34332deec61f2c5e14f0b5f4d220af94d830067e453ee21befe2` |
| `claims.json` | 46059 | `8ba413bc2153b76aec4d876186040b4412e999a49dd828d53284c399b1eb284c` |
| `statements.html` | 35272 | `198f00c175179f0b2a7f86d81e0fee771cb9bc0a402bd96ee058cecb4d4b56af` |
| `ci-log.txt` | 82968 | `7ea132ed31da8304459fa670d7026c47cefb4df14c0d971526e956e6990c1fdf` |
| `ci-run.json` | 3963 | `344eb90d5008e97079e66c80cecea019b851b1f34c5d67a5d06aeeaa0621ea9a` |

Index files `START_HERE.html`, `manifest.json` and `CHECKER_SHA256SUMS` list this handle, so their hashes are not repeated here; they are in `CHECKER_SHA256SUMS`, which `manifest.json` and `START_HERE.html` also reference.
The bundle holds `HEAD` and `main` at the pinned commit (`git bundle create <f> HEAD main`). The archive is `git archive` of the same commit; its pax comment is the commit id.

### 2b. The Lean chain — 72 sources, each a direct download

Address of each file: `https://eulershiddenl.ink/proofs/checker/sources/<name>` . Commit-pinned alternative: `https://raw.githubusercontent.com/Coppalini-Architecture/coppalini-architecture/7737212b27eb4d1d36d2bd6644a7541a3ebe0883/proofs/<name>` (compare with the sha256 column). The release verifier compares each served file with the archive. `role` marks the 23 files in the 011 import closure; `v9-pin` marks the 14 files cited by the paper's Appendix A.12.

| Source | SHA-256 | Role |
|---|---|---|
| `ADMFunctional010d.lean` | `193f96f3cae8403393c73f13334d6a99ce6aa2e9c2876a9083de505184106fd7` | other-proof-source |
| `ADMGradient010p.lean` | `a692f5ef46d5015ab7f7e2574675f436b076e2cccf52c48774b2c1e888e30e75` | other-proof-source · v9-pin |
| `ADMGravity010c.lean` | `e64876b68f11b718002318b391e7a430e9ffb9fae54037475efcdf14430f5ea3` | other-proof-source · v9-pin |
| `CHSH.lean` | `bea123b7643911b1aaffd75f753819b2ad42d28465212c13d2614f67640ff72e` | other-proof-source |
| `CanonicalPoisson010f.lean` | `231a54e4519335e98949e764d3e842e44499e2cc8ec2d19cfea2adc024301a60` | other-proof-source |
| `CanonicalTwoSite010m.lean` | `939b920992b6b535c6a2d1209935f638d388caa3c66aa94137e087e95c6af043` | other-proof-source |
| `ConnectionPalatini010h.lean` | `abb84e969eef63fb68f06c4cdceb719cacc140dbbaca28dd97bb0634931f5398` | other-proof-source · v9-pin |
| `ContractedPalatini010j.lean` | `06b6c2dec37050d36112314d651a5b2499e96e04ee03b13d64cfbf7def80ed4c` | other-proof-source |
| `CotangentLift010o.lean` | `95e97d36b87e0efdecf069db6c39ce08336546aa9da7c6c3dac8690b0290c6f9` | other-proof-source |
| `CovariantStokes010k.lean` | `02457baf9a057746e796ffb52a1dc6856f42e3d7cb914d0cd00840171402f2b1` | other-proof-source |
| `CurvedEH010i.lean` | `725bd9431b3503cbb138e4b2f6e25ccb78c0bf6e61e166f88e68c5020cf15d11` | other-proof-source · v9-pin |
| `CurvedEHVariation010j.lean` | `f375ba13170c17970cfbd2746a65ab0d385eb5a3e07cda03178874fc63142519` | other-proof-source · v9-pin |
| `DeWittCovariant010p.lean` | `e0df9969bdf0803964fcab76a69434dcf61100097e4ef330231b7bcc7aa1825c` | other-proof-source |
| `DoubleStokes010l.lean` | `9e9dc73171e7e6fc9072c5cd50dff01172c5b24db174924d9b68293a4e4ab5a6` | other-proof-source |
| `FieldAttachment010s.lean` | `6e9fc1160730a479043d01be40321970e5b760387f562c0031846c5fbd36ffd2` | other-proof-source · v9-pin |
| `FlatEH010h.lean` | `b02cda9fc203242dbdd3c37fa209bf859ea06697908ecbbd67c9336fc5746d08` | other-proof-source · v9-pin |
| `FlatEHFunctional010h.lean` | `6ecf0ccbdf6a8293798efb8cffcc0934d1f3d61ff24be93e780e7a1b2fbff00b` | other-proof-source |
| `FourierCanonical010n.lean` | `d73f45651b142b0e9003747584fb53c17b6e68f53af96769763da0a62ae87098` | other-proof-source |
| `FourierConstraints010l.lean` | `328fd03d776dcd1da735a9ede1872e19de84e52fb908972464cebaebae5c0c57` | other-proof-source |
| `FourierDiffeo010l.lean` | `dc8c3611ca75c40a381f17762bd35a219c88ba6e5894a5d685420beb7f57aef4` | other-proof-source |
| `FourierGradient010n.lean` | `9733b574e102fbbe6cbf9e4e204c08ce578a514d2199a8b3ae8cb4336d139b0e` | other-proof-source |
| `FourierHamiltonian010n.lean` | `c60c9433de8bff0ac9b65182140dc0fd5166f03e06b169f3872b1d1df6414c92` | other-proof-source |
| `FourierNormalBracket010n.lean` | `b883e899384c2096177daa88d159f546bedc157eada4f5dfb723047291e17b63` | other-proof-source |
| `FourierPairing010g.lean` | `c242c40ec52e03e8a42137b4081e5ff9a41542c7da684a735a9fc798ef758059` | other-proof-source |
| `FourierTorus010e.lean` | `4b498e2091c12fb47f84784f94248dad2198bc6947cfb38328857e0c4963e2bc` | other-proof-source |
| `FunctionalClosure010o.lean` | `c1dbd89a1cd68d3241146a6ff720fdf98052819a9a227b80cf445022abc26e13` | other-proof-source · v9-pin |
| `GaugeEnergy010o.lean` | `3cdae9ebbf99347ffa9081fb88733a80afa55c0423c497129199dfec63f9e711` | other-proof-source |
| `GaugeMatterTrunk011f.lean` | `f274a6163d6695ae72828eb8fce01cca452e39a68df432628864dcdf1a9a6e58` | 011-closure |
| `GlobalCoverage011i.lean` | `cde03df861bdc36366cb1505dd47c6177e16b1e195d9431cad5b0f5f03a859c5` | 011-closure |
| `HiggsMass.lean` | `168eea9a2c00b24946a819acc05ad87187971471b80bfe756392a80654d0247e` | 011-closure |
| `ImprovedMaxwell010o.lean` | `67fc2401ae0bd04e40385e38c87dc759c9090097a59094aff4809090b114c687` | other-proof-source |
| `JetStokes010e.lean` | `14ef71bffd92b4e2abf44601a389fb0bcae6841a724e32b6a61cc6ca51b857bb` | other-proof-source |
| `LaurentPoisson010g.lean` | `02a28107ff158de46e7fd38fda3e1e39ddb15176860218f7f8c51b2ca37a801e` | other-proof-source |
| `LeviCivitaCurrent010k.lean` | `bedabb92d9f738fee27da5acd2e053a0b1496af9a205769d4cc61ebf8b558c01` | other-proof-source |
| `LinearTransport010f.lean` | `1b04c29c8023e7f6a1c9dc3718e273d203f1c6cca08fdc3593066377e7f31b36` | other-proof-source |
| `MagneticValueAtPi0.lean` | `7dfd4d163acb0a6b8089b393e9fe2f676d2d158c93be83ca5b8a7f05b495d1e6` | other-proof-source |
| `Maxwell010b.lean` | `32dabac0f2c1e8756619b32fb90a66c58e1aa6e36445422edfe0c3e3982e9c8a` | other-proof-source · v9-pin |
| `MetricDeterminant010i.lean` | `a5736ce3655276db9a36731c92d67a133bf99a9a6b5daf4c1c51cc63675677e2` | other-proof-source |
| `MetricInverse010i.lean` | `3e05175a6f73a9c10cfaf55c7b800919cf19af020a58face7261626dce928543` | other-proof-source |
| `MetricShift010p.lean` | `51b30c66816935a23cf7500892b11252c0230c5208e481a36e86ef0f9cf09f25` | other-proof-source |
| `MetricVolume010k.lean` | `5e01b99cabd6d799e13b800f349481b381696d24b723e0f86d7310cc50eac4cc` | other-proof-source |
| `MultiplierElimination.lean` | `dcdc6cf3720db36f75b0a4756f19e79a5e98244ba2b381da01f5111cdabb5baa` | other-proof-source |
| `ObservableExposure011h.lean` | `cedb17868f06775dc990effd2bf3465773aa82b1df5ffeb350540af58006cc32` | 011-closure |
| `PalatiniBoundary010i.lean` | `74eaf612949f27f353f530aa9f32ca873acbe5d0e0ab081ecc848c6e7c6714ed` | other-proof-source |
| `PrimeRationalSymplectic010t.lean` | `8a922b874f02a70d2e24f17a3e754f1e3d9e6278e46435da6b95101ac81a4982` | other-proof-source |
| `ProjectiveReturn.lean` | `c26e6948eb26e0f3081ab37b35732f029c33a37acc4eb02090cfcf6203f320b2` | 011-closure |
| `QuadraticTransport010m.lean` | `e23fb177f3a24c1d4efc320c4fbfee8ebb4d5c0f0dea1d6f55057da5106fe093` | other-proof-source |
| `QuantumStateBoundary011g.lean` | `3941f8bae64d20231bede50c8a03a50b27d1f950aa0824d3a69569e2013aaa5f` | 011-closure |
| `RootCarrier.lean` | `9a73b710327f166734179b25867ddfbb796b8b5c1595c6c6f60a9d3eda1723bb` | 011-closure |
| `RootFieldLift011a.lean` | `74f272efe5507678e3463672d2c5fd71a15002f63c0f3b4cfa5dc8ff9e15947c` | 011-closure |
| `RootProjectiveAdapters.lean` | `46975cb01e96ddad4c716749c5d5f127ee664a76add6155ead0fbe80eb6890b4` | 011-closure |
| `RootProjectiveAdapters_v2.lean` | `4ed76fa8c5292e82db70f4c916b27406f234c7fdee53456d6eb6c533dc8bdfb3` | other-proof-source |
| `RootToPhysicsManifest011j.lean` | `8dfad7019d94343af5aba2cee26d02483092ae022ded18cc7cbcc849337cda22` | 011-closure |
| `SinglePoisson010o.lean` | `bcabecaf0830477ce453bf36a6c9cc414dc6334b2f19850261125135fea78f14` | other-proof-source |
| `SmoothSuture011c.lean` | `33b8aa442da975bcff85425dbea8dea09e86219cbf5ba407f45283ad9475df99` | 011-closure |
| `SmoothTransport010o.lean` | `12d7e2f88ed68e9d959077bb849b23a10024f32776493c48694fc29d8c59b635` | other-proof-source · v9-pin |
| `StabilizerDim.lean` | `acd44a43dbcc88a93ab29602f74256f90876309ab55c675cd57109e9564fd8e7` | other-proof-source |
| `SutureActualMinor011c.lean` | `f0541ba474e80dd3164c635f0aace47aaa46533e59631a5ccac7cb69d4fdbdeb` | 011-closure |
| `SutureClassical011d.lean` | `7dc92e7c5fa1ec8eb41265048166f2f3cb0fb422f5a8a98bc8cfeb4a002d368b` | 011-closure |
| `SutureCovariance011c.lean` | `1bdee7a80d6c094d5c4e5243b62fd6608949c7629871c83deb6e6aabf1d3a88a` | 011-closure |
| `SutureDirac010a.lean` | `36507e0cca26a7f699128f5866def6632ce3b3fdb776489186a11d08733bb8bd` | other-proof-source · v9-pin |
| `SutureLDU011c.lean` | `71d6b5d2eeb3ec0a5d7373f73dbaf53366da3339f98f596bb09ad06d64134cfd` | 011-closure |
| `SutureLDUCertificate011c.lean` | `88ac0b9813a49f031cb54f17eb2a976d33974515c415d6982813ce595e633231` | 011-closure |
| `SutureLDUEntries011c.lean` | `1f0604d78c638b1651c5c9349f2c0b11c9b33d25f2b5947207e3597880756c34` | 011-closure |
| `SutureLDUWitness011c.lean` | `1415a43bf55327d037a0eac9e0268060403cb3b0ac368622f7b8adf73fb86580` | 011-closure |
| `SutureOpenBranch011c.lean` | `cf87f7ebb9b3e426475ab16db539deeee6db1774dd90a1e01db6b1cc57ecc7b8` | 011-closure |
| `SutureRegular011c.lean` | `6d7b48da0d88b98410286a954312dcf3427fe4ec1cdaf1d23a9b0fcb39871f52` | 011-closure |
| `SutureS02Unconditional011e.lean` | `4764d6ea1937019ea5263ff5d831c791f06677b0632e12f215fc31a51b51f53d` | 011-closure |
| `SutureSignature011b.lean` | `e6ec4e37a1c96bb4c510b8905b04183ce4b6ec7d36ebfcae07e973ecee8fa7ae` | 011-closure |
| `UniversalClosure010u.lean` | `47aeccb2ac51e3a79b13c9777f34c1bf000d8833c19c1f597c15a1862e3e4ed7` | other-proof-source · v9-pin |
| `YMDiracGapAudit010q.lean` | `3b404faf2e086c462b09e681855d5c17f3e8865e4a0b7b337348410135d9e25a` | other-proof-source · v9-pin |
| `YMGapRefusal010r.lean` | `4be5e5128e7557606b544b60ee4c605044cf81a41f0948683c9d5751a59269fa` | 011-closure · v9-pin |

Support files (lakefile, manifest, toolchain, tracked-file ledger, scripts, workflow, 011 index): see `manifest.json` → `support_files`; each is served under `https://eulershiddenl.ink/proofs/checker/support/`.

### 2c. The paper (GitHub `main`; the site carries R27, not v9)

| File | SHA-256 |
|---|---|
| `papers/theory-of-everything/v9/the_theory_of_everything_v9.pdf` | `50d498f41807d868949bc526995f4160f37f31cf6c4df770a558d7e8bbbfafc8` |
| `papers/theory-of-everything/v9/the_theory_of_everything_v9.tar` | `b3e5c07d687106e9981a6d0ae096ea8dccbe63137ada53c646e9ddfdbadd90d4` |

Address: `https://github.com/Coppalini-Architecture/coppalini-architecture/raw/main/papers/theory-of-everything/v9/<file>` . Release record: `RELEASES/2026-11-28-theory-of-everything-v9.md`.

## 3. Verify

### 3a. Identity of the two downloads (about 30 MB; any POSIX shell with git)

```sh
B=https://eulershiddenl.ink/proofs/checker/
curl -fsSLO ${B}Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.bundle
curl -fsSLO ${B}Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.tar.gz
cat > SUMS <<'EOF'
21e00200fa5f2dd58a8a8ca782180aa04762855d22d4e82eecaaa12f15b05725  Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.bundle
cc2620c4636d18e876ee69a5ef18488c4f357a0cc996a821a9843bad3bd445b9  Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.tar.gz
EOF
sha256sum -c SUMS                                   # expect: both OK
gzip -dc Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.tar.gz | git get-tar-commit-id          # expect: 7737212b27eb4d1d36d2bd6644a7541a3ebe0883
git clone -q Coppalini_Lean_Checker_v9_7737212b27eb4d1d36d2bd6644a7541a3ebe0883.bundle repo && git -C repo rev-parse HEAD   # expect: 7737212b27eb4d1d36d2bd6644a7541a3ebe0883
(cd repo && python3 -I scripts/verify_archive.py)   # expect: PASS: 426 tracked files match SHA256SUMS
```

### 3b. Replay in Lean (the steps CI ran)

```sh
cd repo
curl -fsSL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o /tmp/elan-init.sh
sh /tmp/elan-init.sh -y --default-toolchain leanprover/lean4:v4.33.0   # then put ~/.elan/bin on PATH
lake update
lake exe cache get Mathlib.Geometry.Manifold.Instances.Real
git checkout -- lake-manifest.json                  # restore the tracked manifest bytes
python3 scripts/compile_lean_011.py                 # expect: 010a--010u + 011a--011j compilation PASSED. Log: build/011-lean.log
python3 scripts/verify_lean_011.py --log build/011-lean.log
                                                    # expect: 011 PASS: 23 closure sources scanned; 106 theorem audits checked; 26 pinned hashes verified
```

The CI log (`ci-log.txt`) prints each of these lines with the commit. The release retains the log and the per-theorem axiom reports (72 theorems; allowed axioms: `Classical.choice`, `Quot.sound`, `propext`); it does not retain `build/011-lean.log` (106 audits).

### 3c. The paper's readers

```sh
tar -xf the_theory_of_everything_v9.tar && cd toe
sha256sum -c SHA256SUMS                                  # expect: 9 files OK
PYTHONHASHSEED=0 python3 -I receipt/check.py > c.txt
grep -c '^PASS' c.txt; grep -c '^FAIL' c.txt; tail -1 c.txt   # expect: 89, 0, RESULT PASS
diff c.txt receipt/RESULTS.txt                           # expect: no output
pip install sympy mpmath                                 # imported by the second reader; see §6 O1
PYTHONHASHSEED=0 python3 -I receipt/check_hamiltonian.py > h.txt
grep -c '^PASS' h.txt; grep -c '^FAIL' h.txt; tail -1 h.txt   # expect: 9, 0, RESULT PASS
diff h.txt receipt/RESULTS-hamiltonian.txt               # expect: no output
```

Observed on 2026-11-29 (Python 3.13.18, sympy 1.14.0, mpmath 1.3.0): both transcripts byte-identical to the shipped `RESULTS` files, and identical under `PYTHONHASHSEED` 0, 1 and 12345.

### 3d. Release-surface verifier (site repository)

`python3 -I tools/verify_checker_release.py --deep` re-checks: ledger coverage, every hash in the manifest, bundle/archive identity, served sources against the archive, the CI log hash and green steps, the axiom allowlist, and, for each of the 20 claims, that its theorem exists in the served source, appears in the receipt's axiom report and in the CI log, and that its origin list matches the `Certified [...]` term in the source.

## 4. Bridge: paper Appendix A.12 ↔ this release

```
ENTRY      v9-pin-coverage
SOURCE     the_theory_of_everything_v9.tar → toe/lean/PIN.txt
PIN        commit b9e939d514a63fb021592f79a316f70cbc70ed8a; 14 files; Lean 4.33.0, core libraries
RESULT     14 of 14 files byte-identical at 7737212b27eb… (sha256 compared against PIN.txt; rows tagged v9-pin in §2b)
PIN SAID   "not done: no local Lean replay; the CI receipt (run 43910079607) is source-reported and its log is not retained by the inventory page"
NOW        CI run 46281928019 elaborated the same files (step 'Elaborate root, 010a--010u, and 011 composition sources': success); log retained, hash in §1
BOUNDARY   the elaboration covers the 010 files; the 72 per-theorem axiom reports in this release are for 011 theorems. No per-theorem axiom lines for the 010 files are in this release's log.
BOUNDARY   the paper cites 010a–010u only. The 011 chain (root → field lift → physics → observable) is not cited by the paper, and the paper states the Lean carriers place no entry on the register's ladder.
```

Two numbers that coincide and are different objects:

- The paper's "31 nonempty sub-jurisdictions of J₀" is 2⁵ − 1 (five requirements). The manifest's 31 is `remaining_offices_count = 5 + 5 + 7 + 7 + 7` (S-02 … S-06 obligations). They are not the same count.
- The paper's "7" is the 2³ − 1 sub-jurisdictions contained in {R1, R2, R5} once two placements are withdrawn to unbuilt (the audit's Theorem 5.2). S-06's `s06_obligation_count = 7` counts open sectors. Likewise unrelated.

## 5. Disposition of the external audit

Status words: **MET** (evidence in this release) · **PARTIAL** · **OPEN** · **PAPER** (concerns the v9 paper, not the Lean release; routed, not adjudicated here). Audit statements about the paper were not re-derived for this handle.

### 5a. What the audit had not seen

| Audit item | Status | Evidence |
|---|---|---|
| Lean compile and CI; whether the commit contains the committed 011c–j sources | MET | CI run 46281928019 green on the pinned commit; archive holds 18 files named `*011*.lean` (23 in the 011 closure); `manifest.json` lists each with sha256 |
| Reader scripts (`check.py` 89 PASS; `check_hamiltonian.py` 9 PASS) | MET | reproduced; see §3c |
| Unread sources (`HiggsMass`, `SutureSignature011b`, `SmoothSuture011c`, `SutureCovariance011c`, LDU bodies) | MET | each is a direct download in §2b |
| Han and Bruno et al. citations | OPEN | outside the Lean release; not addressed here |

### 5b. Conditions to sign typed closure (audit "A")

This table records the original release. The later receipts for A1 replay, A2 naming, and A3 root usage are appended in §8.

| Audit item | Status | Evidence / boundary |
|---|---|---|
| A1 CI receipt for the committed SHA | MET | `receipt.json`, `ci-log.txt`, `ci-run.json` |
| A1 independent kernel replay (`lean4checker`) | OPEN | not run; CI elaborates with `lean` and prints `#print axioms`; no `lean4checker` step exists in the workflows |
| A2 corrections returned for S-02, S-03, S-04 and the receipt | MET | S-02 → C2 (`SixBracketStatement`, `s02_conditional_exact`); S-03 → C3 (own obligation types per stage); S-04 → C4 (`CommutatorProfileBoundary`; `PhysicalStateConstruction` removed); receipt → C5 (`PassMeaning`, `decideReceipt`). C1, C6, C7, C8 are further corrections (compile order; S-06 as coverage ledger; selector completeness; massless-neutrino scope) |
| A2 the `rootDerived` item | UNMAPPED | no correction in C1–C8 is recorded against it. At the pinned commit the tag `OriginTag.rootDerived` is unchanged (`RootFieldLift011a`), enters a certificate only through `RootCertificate`, and appears as `Certified [.consistencyFixed, .rootDerived]` in `SutureSignature011b` and `GaugeMatterTrunk011f`. Flagged for the author |
| A2 claims ledger whose status words are CI-checked against the Lean origin tags | PARTIAL | §3d: theorem names, axiom-report membership, CI-log membership and `Certified [...]` origin lists are machine-checked in the site-integrity workflow (run 46283721176). The free-text `scope` and `does_not_claim` strings are not machine-checked; the check is outside the Lean workflow |
| A3 root-usage report per headline theorem | OPEN | not built. Nearest records: per-claim origin lists, and `finiteSignatureBinding_is_not_root_only`, `trunk_is_not_root_only`, `imported_is_not_root_only` (provenance tags, not term-level dependence on root declarations) |

### 5c. Evidence for the physics target (audit "B") against the manifest's remaining offices

The manifest (`RootToPhysicsManifest011j`) retains 31 offices: S-02 5, S-03 5, S-04 7, S-05 7, S-06 7 (`remaining_offices_exact_composition`, `remaining_offices_count`). The audit's table was written without sight of it; its rows line up with the constructors as follows.

| Audit row | Manifest office (constructor) | Status |
|---|---|---|
| B1 inhabited `SmoothCompletion` | `S02Obligation.smoothCompletionPremises`; claim `s02-conditional-six-brackets` quantifies over every completion and states it does not claim one exists | OPEN |
| B2 SD.21 formalised | no constructor of its own; S-02 composition (011d, 011e) takes the completion as hypothesis | OPEN |
| B3 root-as-hypothesis theorem that fails for other carriers | none | OPEN |
| B4 19 parameters as calibrated records; gauge algebra computed | `S02Obligation.calibration`; S-03 `ParameterOffice` selectors; `parameter_total_exact` states the count 19. Whether the gauge counts are computed from the algebra or declared is not re-examined here | OPEN |
| B5 state carrier, physical constraint, positive inner product, unitary evolution, classical limit, UV completion | `QuantumOffice`: `stateCarrier`, `physicalConstraint`, `positiveInnerProduct`, `unitaryEvolution`, `classicalLimit`, `ultravioletCompletion` | OPEN (1:1 by name) |
| B6 finite overlap β±(P_TT) ≠ 0 on a fixed packet | `QuantumOffice.finiteHelicityOverlap` — the seventh S-04 office; the audit's B5 calls its six "seven", B6 supplies the seventh | OPEN (1:1) |
| B7 one filled S-05 receipt (apparatus, calibration, held-out data, pre-registered tolerance) | `ObservableOffice`: `forwardModel`, `parameterOrigins`, `uncertaintyPropagation`, `apparatusModel`, `calibrationRecord`, `heldOutMeasurement`, `frozenDecision`. The contract exists (`decideReceipt`, `pass_is_attainable`); no filled receipt | OPEN |
| B8 witnesses for the 7 open S-06 sectors | `GlobalSector`: 8 constructors, 7 open (`s06_obligation_count = 7`); `coverage_ledger_lists_each_sector_once`. The other placements the audit lists (`dein`, `ddyn`, `dthermo`, Euler cross quartic, supercharge) are paper-level, with no Lean office | OPEN |

### 5d. Structural points on the paper

| Audit point | Status | Note |
|---|---|---|
| P1 "Complete" is cheap: a placement needs only a burden, a falsifier and a jurisdiction | PAPER | no Lean counterpart; the release instead lists every remaining office as an obligation (31) |
| P2 the demands are author-chosen (J₀ by fiat) | PAPER | acknowledged in the paper's §8 per the audit |
| P3 the four closed demands do not use the root; the root is ornamental | PAPER | the Lean release records provenance tags and the three `*_is_not_root_only` theorems, so it does not contradict the reading; it does not test root-necessity (= B3) |
| P4 the Euler adapter is generic | PAPER | no Lean counterpart |
| P5 the two "polarization reads" are one ray | PAPER | no Lean counterpart |
| P6 Theorem 4.2 wording: "fails exactly one clause" vs the inverted-reading mutation failing E3a and E4 | PAPER | wording point for the next paper revision |
| P7 direction-of-dependency prose is the least rigorous section | PAPER | the audit names M4, M13, M14 as the load-bearing controls |
| P8 suggestion: make Complete harder (one closed entry per root-dependent requirement; separate "placed" from "unbuilt") | PAPER | recorded; not adopted or rejected here |

## 6. Observations made while building this handle

- **O1.** `receipt/check_hamiltonian.py` imports `sympy` and `mpmath` (lines 8–9). The paper's README and the release record state the readers use only the Python 3 standard library. `check.py` does. The statement is accurate for one reader. The shipped artifacts are unchanged (their hashes are in §2c); a correction to the in-archive README would be a new revision.
- **O2, original observation.** The `rootDerived` naming item was unmapped (§5b). Its explicit mapping is now recorded in §8.
- **O3.** The paper's 31 and 7 (sub-jurisdictions of J₀) and the manifest's 31 and 7 (offices; open sectors) are different counts (§4).

## 7. Boundary and open items

This release does not claim:

- existence of a SmoothCompletion (its seven premise roles stay hypotheses)
- action density, imported Einstein-Hilbert/Maxwell terms, physical constants, calibration, or boundary completion
- a matter selector, a physical quantum state space, or a Yang-Mills Hamiltonian, Hilbert space, or spectral theorem
- any empirical instantiation, measured value, or held-out result
- a global (non-local) extension of the regular branch

It does not claim the physics target. The 31 offices in §5c are the explicit list of what stays open. It makes no claim about the v9 paper's register verdict ("Closed and Complete", "Derived = false"), which is the paper's own.

Original open-item record (current receipts follow in §8):

1. Independent kernel replay (`lean4checker`) of the 011 closure: not run.
2. Root-usage report per headline theorem: not built.
3. The bundle and archive were re-hashed from the committed site tree (match §2a). They were not re-downloaded from the public host in the build environment, whose network route to that host is closed. The public `manifest.json`, read on 2026-11-29, lists the same two sha256 values.
4. The `Content-Type` served for `sources/*.lean` was not observed. `_headers` sets `text/plain`.
5. `build/011-lean.log` (106 theorem audits) is not retained; `receipt.json` says so.
6. Per-theorem axiom reports for the 010 files are not in this release's log (§4).
7. The `rootDerived` naming fix is unmapped (§5b).
8. `verify_moonlight_receipts.py` (a different release line) prints "DRAFT: two admitted-input self-rejection regressions are present and block promotion". Not produced by this work.

## 8. Current receipts — 29 November 2026

The checker sources remain pinned to `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.
The follow-up tooling is committed at
[`1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd`](https://github.com/Coppalini-Architecture/coppalini-architecture/commit/1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd).
All 72 proof-source files retain the original bytes. The current paper is
[v10, DOI 10.5281/zenodo.24658632](https://zenodo.org/records/24658632);
§§1–7 retain the original v9 checker snapshot and its paper comparison.
The byte-exact [original handle](https://eulershiddenl.ink/proofs/checker/followup/HANDLE_7737212.md)
is retained separately (27,064 bytes; SHA-256
`911dfb3a2b028e0a77c3717d474d13f9a3f836ee58c86b4a60555a0cfb1fad7b`).

The consolidated follow-up record is
[`followup/receipt.json`](https://eulershiddenl.ink/proofs/checker/followup/receipt.json).

| Audit item | Current status | Receipt |
|---|---|---|
| A1 fresh kernel replay | **PASS** | [CI run 46295340324](https://github.com/Coppalini-Architecture/coppalini-architecture/actions/runs/46295340324); [replay receipt](https://eulershiddenl.ink/proofs/checker/followup/011-leanchecker-receipt.json); [log](https://eulershiddenl.ink/proofs/checker/followup/011-leanchecker.log), SHA-256 `f090f40651f87452f63ba8d7fb7aec113752d0e2b26fc6866dd468b3fc546691` |
| A3 root usage per headline theorem | **MET** | [Readable report](https://eulershiddenl.ink/proofs/checker/followup/011-root-usage.md); [JSON](https://eulershiddenl.ink/proofs/checker/followup/011-root-usage.json), SHA-256 `5a8b9afa500f73cb3ad3b768fe5247e7e682d9212ff7a531b816c8b3d70774c0`; 20 claims, 68 distinct theorems, 99 inventoried definitions |
| A2 `rootDerived` naming item | **MAPPED** | [Exact mapping and retained namespace](https://eulershiddenl.ink/proofs/checker/followup/ROOT_DERIVED_MAPPING.md) |
| Public-download SHA-256 verification | **PASS** | [Download receipt](https://eulershiddenl.ink/proofs/checker/followup/download-hash-receipt.json), SHA-256 `395c70f22013881ffe493acd4b43e3ed723c9ee1ed459175cb332d1464579556` |

### 8a. Replay scope

Lean 4.33.0 includes the successor to `lean4checker` as `leanchecker`. The
recorded command is:

```sh
LEAN_PATH=build:proofs lake env leanchecker --fresh --verbose proofs.RootToPhysicsManifest011j
```

CI run 46295340324, attempt 1, completed successfully at 18:38:28 UTC.
The replay ran from 18:32:43 to 18:38:22 UTC with exit 0, a clean worktree,
and unchanged inputs. It replays the target and imported declarations into
a fresh environment under `leanchecker`'s safe-declaration rules, using the
pinned Lean kernel. This supplies a separate kernel replay pass;
the implementation remains Lean's own kernel. The source scan and
per-theorem axiom checks remain part of the CI chain. The replay receipt
records the checked commit, toolchain, Mathlib revision, compiled-input
hashes, command, exit status, run identity, and log hash.

### 8b. Root usage and the naming map

The report reads the compiled theorem statements and proof values. It retains
statement references, proof references, a shortest reference path to each
reported definition, and additional inductive-family references separately.
The inventory distinguishes root matrix values, finite and smooth lifts,
separate signature encodings, and arithmetic support. These are syntactic
dependencies within that declared inventory.

Three concrete readings locate the result:

- `GaugeMatterTrunk011f.standard_model_trunk_exact` has no references to the
  inventory in its statement or proof. Its separate paired carrier
  certificate carries the root-provenance contribution.
- `SutureS02Unconditional011e.s02_conditional_exact` reaches
  `SutureActualMinor011c.eta` and `.chat`, the separately encoded SD.4
  signature functions.
- `RootToPhysicsManifest011j.root_to_physics_statement_exact` reaches those
  SD.4 functions and the `RootCarrier.G2`/`C2` finite-seed branch.

`rootDerived` retains its existing Lean name and means **root-certificate
provenance**, introduced through the closed `RootCertificate` family.
Composite certificates retain their full origin lists. The retained audit
named a correction without supplying a replacement identifier; the mapping
records the exact referents and the reason for preserving this namespace.
It records no outside-reader acceptance.

**Root necessity remains OPEN:** a syntactic dependency report does not
supply the audit's B3 counterfactual theorem about replacement carriers.
The paper's `Derived` predicate retains its own definition.

### 8c. Download observations

The download receipt was completed at 18:09:37 UTC on 29 November 2026.
All nine files were freshly downloaded from Zenodo record 24658632: eight
payloads and `ZENODO_SHA256SUMS`. The command
`sha256sum -c ZENODO_SHA256SUMS` returned eight payload entries OK. The
manifest's observed SHA-256 is
`6ecf04fb24deda2b0eb99306ae0692951888f21460513cc09deb9c57cc0732fa`.

At that observation, all seven corresponding website payloads matched the
same manifest. The original handle from that check is preserved at
[`followup/HANDLE_7737212.md`](https://eulershiddenl.ink/proofs/checker/followup/HANDLE_7737212.md);
this current handle carries the subsequent receipt addendum. Both public
hosts supplied the bundle and archive with the exact
hashes in §2a. The release-surface ZIP and Zenodo checksum manifest belong to
the Zenodo packaging. This observation closes §7 item 3 for the actual
publicly downloaded bytes.

The sampled source `RootFieldLift011a.lean` returned HTTP 200 and
`text/plain; charset=utf-8` at 18:09:37 UTC on 29 November 2026, with the
12,459-byte hash in §2b. This supplies the source-response observation in
§7 item 4.

### 8d. Remaining work

The 31 construction offices in §5c retain their stated scope. The
author-chosen demands and generic Euler-adapter reading in §5d remain routed
to a later paper revision. The current v10 paper already corrects the M14
wording of Theorem 4.2 and the README’s reader-dependency declaration.
A fresh kernel replay and root-usage report supply verification evidence;
they add no witness for an outstanding construction office.

Software Heritage repository-save request **2706939** completed. Snapshot
[`swh:1:snp:813f19685fccf1c342a881eeea16b72a6490c4c4`](https://archive.softwareheritage.org/swh:1:snp:813f19685fccf1c342a881eeea16b72a6490c4c4/)
preserves `main` at `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd` and the
original checker commit `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.
The [archive receipt](https://eulershiddenl.ink/proofs/checker/followup/archive-save-attempts.json)
retains the completed visit and verified branch targets. Wayback submission
reached an authentication requirement; no archived-page timestamp is recorded here.

Handle hash: listed in `CHECKER_SHA256SUMS` and `manifest.json` (`handle`); not self-stated.

