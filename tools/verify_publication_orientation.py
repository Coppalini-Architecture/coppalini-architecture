#!/usr/bin/env python3
"""Verify current reading routes and retained publication artifacts.

Uses only the Python standard library. Hash custody verifies preserved source
bytes; the HTML checks verify routes and reader controls, not field theorems.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urljoin, urlsplit

DEFAULT_ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.ids=[];self.links=[];self.h1=0;self.canonical=[];self.base=None;self.missing_alt=0;self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='base':self.base=a.get('href')
        if tag=='img' and 'alt' not in a:self.missing_alt+=1
        if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
        for key in ('href','src'):
            if key in a:self.links.append(a[key])

def verify(root):
    errors=[];checks=0
    def require(ok,message):
        nonlocal checks
        checks+=1
        if not ok:errors.append(message)
    orientation=json.loads((root/'research/publication-orientation-2026-12-17.json').read_text(encoding='utf-8'))
    custody=json.loads((root/'research/publication-artifact-custody-2026-12-17.json').read_text(encoding='utf-8'))
    for rel,digest in custody['sha256'].items():
        p=root/rel
        require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest,'Preserved artifact changed or missing: '+rel)
    topology=json.loads((root/'research/site-topology-v0.1.json').read_text(encoding='utf-8'))
    routes={r['route']:r['source_files'][0] for r in topology['routes']}
    redirects={}
    for raw in (root/'_redirects').read_text(encoding='utf-8').splitlines():
        parts=raw.split()
        if len(parts)>=3 and parts[0].startswith('/') and parts[2].lstrip('3').startswith(('0','1','2','7','8')):redirects[parts[0]]=parts[1]
    def resolve(route,seen=None):
        path=unquote(urlsplit(route).path);seen=seen or set()
        if path in seen:return None
        if path in routes:return root/routes[path]
        p=root/path.lstrip('/')
        for candidate in [p,Path(str(p)+'.html'),p/'index.html']:
            if candidate.is_file():return candidate
        if path in redirects:return resolve(redirects[path],seen|{path})
        return None
    changed=orientation['review_pages']+['minimum-formal-architecture/index.html','minimum-formal-architecture/quick-start/index.html']
    documents={}
    refs=0
    for rel in changed:
        p=root/rel;require(p.is_file(),'Missing reading page: '+rel)
        if not p.is_file():continue
        text=p.read_text(encoding='utf-8');doc=Page(text);documents[rel]=doc
        require(doc.h1==1,f'{rel}: expected one h1')
        require(len(doc.ids)==len(set(doc.ids)),f'{rel}: duplicate ids')
        require(len(doc.canonical)==1,f'{rel}: expected one canonical')
        require(not doc.missing_alt,f'{rel}: image without alt')
        base=doc.base or 'https://eulershiddenl.ink/'+rel
        for href in doc.links:
            u=urlsplit(urljoin(base,href))
            if u.scheme not in {'http','https'} or u.hostname!='eulershiddenl.ink':continue
            target=resolve(u.path)
            require(target is not None,f'{rel}: missing target {href}')
            refs+=1
            if target and u.fragment and target.suffix=='.html':
                t=Page(target.read_text(encoding='utf-8'))
                require(unquote(u.fragment) in t.ids,f'{rel}: missing fragment {href}')
    home=(root/'index.html').read_text(encoding='utf-8')
    overview_path='minimum-formal-architecture/quick-start/index.html'
    overview=(root/overview_path).read_text(encoding='utf-8')
    require(bool(re.search(r'</header>\s*<div class="eq-band"[^>]*>\s*<div class="eq-gradient"></div>\s*<div class="eq-ruler"></div>\s*</div>\s*<p class="site-description">ZERO-TRUST FORMAL BOOKKEEPING, EXACT-READ AUDITING &amp; RESULTS</p>\s*<main',home)), 'Homepage must retain spectral band, ruler and permanent description ahead of main')
    section_ids=re.findall(r'<section[^>]*\bid="([^"]+)"',home)
    require(section_ids[:4]==['current-work','formal-lineage','gauge-matter','around'],'Homepage result-first reading order changed')
    for script in ['lineage-1028-v0.1.1.js','home-lab-landing.js']:
        require('src="/assets/'+script+'"' in home,'Missing homepage controller: '+script)
    require('data-lab-src="/models/view/clear-onyx-gauge-laboratory-v0.5.9?embed=1"' in home,'Missing running homepage laboratory')
    for id in ['lineage-track','lineage-dialog','lineage-prev','lineage-next','lineage-download','lab-landing']:
        require(id in documents['index.html'].ids,'Missing homepage reader/laboratory control: '+id)
    require(bool(re.search(r'<dialog[^>]*id="lineage-dialog"',home)),'Missing functional homepage dialog')
    require('/minimum-formal-architecture/quick-start/' in documents['index.html'].links,'Homepage lacks overview route')
    require('/minimum-formal-architecture/' in documents['index.html'].links,'Homepage lacks canonical publication route')
    sections=re.findall(r'<section[^>]*\bid="([^"]+)"',overview)
    lineage_order=['minimum-formal-architecture','formal-lineage','minimum-trust-protocol','gauge-matter']
    require([x for x in sections if x in lineage_order]==lineage_order,'Overview research reading order changed')
    for route in orientation['principal_routes']:require(route in overview,'Missing principal research route: '+route)
    for script in ['lineage-1028-v0.1.1.js','reader-tuning.js']:
        require('src="/assets/'+script+'"' in overview,'Missing overview controller: '+script)
    data=json.loads((root/'assets/lineage-1028/lineage-data.json').read_text(encoding='utf-8'))
    records=data if isinstance(data,list) else data.get('records',data.get('cards',[]))
    require(len(records)==24,'Expected all 24 lineage records')
    for id in ['lineage-track','lineage-dialog','lineage-close','lineage-position','reader-protocol','reader-protocol-text','lineage-prev','lineage-next','lineage-inspection-art','lineage-dialog-title','lineage-operation','lineage-equation','lineage-equation-text','lineage-construction','lineage-scope','lineage-source','lineage-download','lineage-dialog-prev','lineage-dialog-next']:
        require(id in documents[overview_path].ids,'Missing overview reader/deck control: '+id)
    require(bool(re.search(r'<dialog[^>]*id="lineage-dialog"',overview)),'Missing functional overview dialog')
    deck_text=(root/'roster/index.html').read_text(encoding='utf-8')
    deck_page=Page(deck_text)
    require('<h1 id="roster-title">Deck</h1>' in deck_text,'Deck title changed')
    require(len(re.findall(r'<tr id="[^"]+">',deck_text))==28,'Expected 28 real-field equation pairs')
    require([int(x) for x in re.findall(r'<article class="reference-card" id="d(\d+)"',deck_text)]==list(range(1,123)),'Expected 122 chronological reference cards')
    require(all('reference-n'+str(n) in deck_page.ids for n in range(1,6)),'Missing additional reference address')
    require('src="/assets/reference-deck-20261229.js"' in deck_text,'Missing reference deck filter')
    require(any(x.get('id')=='roster' and x.get('label')=='Deck' for x in topology['nav_profiles']['primary']),'Primary navigation must name Deck')
    for filename,digest in [('Reference_Deck.pdf','5892fd4d876e37c304d5a0f7fa2cab15a86e3461d1ee6944a5f255328301aa9b'),('Reference_Deck.tex','4a3c78f39d6f4228dbc294809d8e6bf5502c14a445361d06297624586562c65e')]:
        p=root/'papers/reference-deck/2026-12-29'/filename
        require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest,'Reference Deck source identity mismatch: '+filename)
    oldhome=Page((root/'archive/2026-12-13-site/index.html').read_text(encoding='utf-8'))
    require(set(oldhome.ids)<=set(documents['index.html'].ids),'Retired homepage anchor lacks compatibility address')
    # Preserve all former library links; the historical source-tree link belongs in About.
    library=documents['library.html']
    old=Page((root/'archive/2026-12-13-site/library.html').read_text(encoding='utf-8'))
    required={x for x in old.links if x.startswith(('/papers/','/downloads/','https://github.com/','https://doi.org/'))}
    relocated={'https://github.com/Coppalini-Architecture/coppalini-architecture/tree/6996eea6255d109f7c281755c557c74360039e32'}
    require((required-relocated)<=set(library.links),'An archive source/download link was dropped: '+str(sorted((required-relocated)-set(library.links))))
    require(relocated<=set(documents['about.html'].links),'Historical source-tree link missing from About')
    for snapshot in orientation['historical_page_routes'].values():
        if snapshot.endswith('.html'):
            t=(root/snapshot.lstrip('/')).read_text(encoding='utf-8')
            require('<meta name="robots" content="noindex, follow">' in t,'Historical snapshot must remain noindex: '+snapshot)
    # Released files must match the reviewed publication identities.
    release=orientation['release']
    folder=root/'papers/proper-time/v1.0'
    book='Proper_Time_Gauge_Transport_and_the_Einstein_Maxwell_Hamiltonian'
    reader='Unified_Readers_Orientation_Dossier_and_Glossary'
    for name,key in [(book+'.pdf','paper_pdf_sha256'),(reader+'.pdf','reader_pdf_sha256')]:
        p=folder/name
        require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==release[key], 'Released PDF identity mismatch: '+name)
    require(release['canonical_pages']==67 and release['reader_pages']==11,'Reviewed edition page counts changed')
    require('release-files' in documents['proper-time/index.html'].ids,'Missing publication file index')
    # Reuse the existing immutable-release checks; the old R59 layout is archived.
    legacy=root/'tools/verify_r59_publication.py'
    spec=importlib.util.spec_from_file_location('legacy_publication_checks',legacy)
    module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module);module.ROOT=root
    for name in ['symmetric_minimum_release','capstone_release','smooth_completion_receipt','closure_status_receipt','root28_reader_candidate','external_reader_release_boundary']:
        getattr(module,name)(errors)
    print(f'Checked {len(custody["sha256"])} preserved artifacts, {len(changed)} reading pages, {refs} local references and 24 lineage records.')
    if errors:
        for e in errors:print('FAIL:',e)
        return 1
    print(f'PASS: {checks} source-custody and reading-route checks; inherited artifact checks passed.')
    return 0

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,default=DEFAULT_ROOT);args=parser.parse_args()
    raise SystemExit(verify(args.root.resolve()))
