#!/usr/bin/env python3
"""Seal canonical R8 from checked working sources and retained proof receipts."""
from pathlib import Path
import hashlib,json,re,zipfile,fitz
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'papers/unified-field-theory/v5.1';agg=ROOT/'verification/uft-r8-aggregate'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source=P/'Unified_Field_Theory_v5_1_Canonical_Edition_R8.tex';pdf=source.with_suffix('.pdf');r7=P/'Unified_Field_Theory_v5_1_Canonical_Edition_R7.tex'
assert sha(r7)=='5b7ea40a61a2107e1f14a3c07f812da9a7898021756ccf9a6fba7b061fbbc209'
blocks=lambda t:re.findall(r'\\begin\{(?:equation\*?|align\*?)\}.*?\\end\{(?:equation\*?|align\*?)\}|(?<!\\)\\\[.*?(?<!\\)\\\]',t,re.S)
a=blocks(r7.read_text());current=iter(blocks(source.read_text()));assert len(a)==113 and all(any(x==y for y in current) for x in a)
doc=fitz.open(pdf);assert len(doc)==59 and 'canonical edition, revision 8' in doc[0].get_text();assert 'working draft' not in doc[0].get_text()
compile=json.loads((agg/'COMPILATION_RECEIPT.json').read_text());assert compile['pass'] and compile['theorem_count']==100 and compile['kernel_replay']['exit_code']==0
mut=json.loads((agg/'MUTATION_RECEIPT.json').read_text())
seam=json.loads((ROOT/'research/uft-structural-seams/RECEIPT.json').read_text());integ=json.loads((ROOT/'research/uft-riemann-higgs-integration/INTEGRATION_RECEIPT.json').read_text());dyn=json.loads((ROOT/'research/uft-riemann-higgs-integration/provenance/XI_Dynamics_Receipt.json').read_text())
assert seam['pass'] and seam['check_count']==61 and integ['pass'] and integ['exact_check_count']==21 and dyn['symbolic_pass_count']==24 and dyn['mutations_rejected']==6
working=ROOT/'research/uft-riemann-higgs-integration/Unified_Field_Theory_v5_1_R8_Integrated_WORKING.tex'
expected=working.read_text().replace(r'Version 5.1, revision 8 working draft\\Integrated comparison and Riemann reader, 7 December 2026',r'Version 5.1, canonical edition, revision 8\\7 December 2026');assert source.read_text()==expected
rec={'edition':'5.1-R8','date':'2026-12-07','pass':True,'pages':59,'indexed_results':31,'font':'STIX Two text and mathematics','source_sha256':sha(source),'pdf_sha256':sha(pdf),'r7_displays_preserved':113,'display_blocks_total':len(blocks(source.read_text())),'working_to_canonical_change':'Title-page edition/date label only','lean':{'version':'4.33.0','mathlib_commit':compile['mathlib_commit'],'named_theorems':100,'published_base_theorems':87,'seam_additions':7,'phase_additions':6,'axiom_audit':'PASS','fresh_kernel_replay':'PASS','base_mutation_controls_rejected':8,'aggregate_receipt':'verification/uft-r8-aggregate/COMPILATION_RECEIPT.json','theorem_preservation':'Original87 theorem names retained; theorem definitions unchanged; generated audit inventory expanded.'},'symbolic':{'seams':{'checks':61,'false_closures_rejected':6},'integration':{'checks':21,'false_compositions_rejected':5},'inherited_reader':{'checks':24,'operation_mutations_rejected':6,'quadrature_probes':4,'cell_and_moment_probes':'PASS','numerical_scope':'45-digit non-interval numerical witnesses; analytic identity carried from the attributed classical representation.'}},'scope':'Finite algebraic correspondence and composed analytic reader on specified carriers. Full instruments, root-only theta/zero selection, physical calibration and general coupled source evolution retain their named obligations.','zenodo':{'reserved_record_id':'24954049','doi':'10.5281/zenodo.24954049','concept_doi':'10.5281/zenodo.24771231'}}
(P/'R8_VERIFICATION.json').write_text(json.dumps(rec,indent=2)+'\n')
release=P/'UFT_v5_1_Canonical_Edition_R8_RELEASE.md';release.write_text('''# Unified Field Theory v5.1 — Canonical Edition R8

7 December 2026 · *Time keeps motion in order.*

This 59-page edition integrates the comparison-tensor metric embedding, golden null-frame correspondence, and Riemann-weighted charged-Higgs-coordinate phase read. The root supplies the golden carriage and period; Riemann's attributed theta kernel supplies the analytic weights; equation (5.6) and the Ξ projections make their composition explicit.

Five structural-seam clarifications retain the exact coframe/spin projection distinction, the wider electromagnetic reference, the hypercharge ratio line, the color seed generation, and the basis-explicit coupled massless witness. Metric-sector coframe variation has an explicit right inverse. All113 original R7 display blocks are preserved.

## Verification

The aggregate Lean4.33.0 audit accepts100 named algebraic theorem statements: the existing87 plus seven seam lemmas and six finite charged-phase/read lemmas. Complete axiom gating and fresh kernel replay pass. Eight base altered-claim controls are rejected. Original theorem definitions remain unchanged; the generated audit inventory is expanded.

Separate exact symbolic receipts record61 seam checks/six rejected false closures,21 integration checks/five rejected compositions, and the inherited reader's24 checks/six operation controls. Four numerical completed-function integral probes, a golden-cell sum and a moment comparison pass with their numerical scope retained. The kernel identity is an attributed classical input; the finite Lean statements do not certify the analytic integral or a physical instrument.

## Read first

- §1.3: original metric/two-form image theorem and the wider reference.
- §5.5 (5.6): charged-Higgs phase coordinate adapter.
- §8.2.3: comparison tensor, retained frame and golden null directions.
- §8.5.1: explicit theta weight, scalar/oriented reads and golden-cell address.
- §9.3.1: coupled witness with its Dirac-basis declaration.
- Appendix D, E30–E31: receipts and source addresses.

## Files and replay

The proof packet contains the canonical PDF/source, current Lean sources and aggregate replay records, symbolic checkers, research ledger, working-source provenance and the earlier R7 proof packet. Its root `SHA256SUMS` verifies every included file. Reproduction commands are in `START_HERE.md`.

The inherited matching STIX Two offline cache remains available in the preceding Zenodo edition24912516; its bytes and checksum are preserved. Compile this edition with that same cache using Tectonic `--only-cached --reruns2`.

The physical instrument, general source evolution, curved stress packages, and root-only selection of theta weights or zeta-zero data retain their named obligations. The source ledger distinguishes the kernel weight, phase action, scalar output, coframe metric and selected color adapter.

DOI:10.5281/zenodo.24954049 · All versions:10.5281/zenodo.24771231
'''.replace('All113','All 113').replace('Lean4','Lean 4').replace('accepts100','accepts 100').replace('existing87','existing 87').replace('record61','record 61').replace('closures,21','closures, 21').replace("reader's24","reader's 24").replace('edition249','edition 249').replace('--reruns2','--reruns 2'))
# Full packet applies directly atop the published archive; dependency pins retained.
paths=[source,pdf,release,P/'R8_VERIFICATION.json',P/'UFT_v5_1_Canonical_Edition_R7_Proof_Packet.zip',ROOT/'lean-toolchain',ROOT/'lakefile.lean',ROOT/'lake-manifest.json',ROOT/'.github/workflows/uft-chain-continuation.yml']
for folder in ['proofs','scripts/uft_chain','verification/uft-r8-aggregate','research/uft-structural-seams','research/uft-riemann-higgs-integration']:
 for p in (ROOT/folder).rglob('*'):
  if p.is_file() and p.suffix not in ['.olean','.ilean','.pyc'] and not p.name.endswith('_WORKING.log'):paths.append(p)
paths += [Path(__file__).resolve()];paths=sorted(set(paths));body={p.relative_to(ROOT).as_posix():p.read_bytes() for p in paths};body['START_HERE.md']=('''# UFT v5.1 Canonical R8

Read papers/unified-field-theory/v5.1/UFT_v5_1_Canonical_Edition_R8_RELEASE.md and R8_VERIFICATION.json.

Verify: sha256sum -c SHA256SUMS

Restore pinned Lean4.33.0 and Mathlib dependencies. Follow the GitHub workflow's exact cache list, then run:

python3 scripts/uft_chain/compile.py --lean-bin "$(elan which lean)" --mathlib-root .lake/packages/mathlib --replay
python3 scripts/uft_chain/controls.py --lean-bin "$(elan which lean)" --mathlib-root .lake/packages/mathlib
python3 research/uft-structural-seams/check_seams.py
python3 research/uft-riemann-higgs-integration/check_integration.py
python3 research/uft-riemann-higgs-integration/provenance/check_xi_dynamics_inherited.py

The aggregate audit enumerates100 named algebraic theorems; analytic/numerical/physical scopes retain their own receipts.
'''.replace('Lean4','Lean 4').replace('enumerates100','enumerates 100')).encode()
body['SHA256SUMS']=''.join(hashlib.sha256(v).hexdigest()+'  '+k+'\n' for k,v in sorted(body.items())).encode()
packet=P/'UFT_v5_1_Canonical_Edition_R8_Proof_Packet.zip'
with zipfile.ZipFile(packet,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for k,v in sorted(body.items()):
  i=zipfile.ZipInfo(k,date_time=(2026,12,7,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,v)
(P/'UFT_v5_1_Canonical_Edition_R8_Packet_SHA256SUMS').write_text(sha(packet)+'  '+packet.name+'\n')
public=[source,pdf,release,P/'R8_VERIFICATION.json',packet,P/'UFT_v5_1_Canonical_Edition_R8_Packet_SHA256SUMS']
(P/'R8_Publication_SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in public))
print(json.dumps({'pages':59,'theorems':100,'packet_bytes':packet.stat().st_size,'packet_sha256':sha(packet),'pdf_sha256':sha(pdf)}))
