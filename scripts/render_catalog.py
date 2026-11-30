#!/usr/bin/env python3
"""Render truthful human-readable catalog from canonical registry."""
import csv,json,sys
from sync_library import ROOT, verify

def md(s): return str(s or '—').replace('|','\\|').replace('\n',' ')
def render():
    lib=ROOT/'library';ts=json.loads((lib/'templates.json').read_text())['templates'];assets=json.loads((lib/'assets.json').read_text())['assets']
    avail={t['id']:verify(t) for t in ts}; initial=[t for t in ts if t.get('collection')=='initial']; local=sum(avail[t['id']] for t in initial)
    fields=['id','title','genre','collection','priority','source_type','source_url','source_path','local_path','sha256','download_status','rights_status','audit_status','qa_status','release_eligible','local_verified']
    with (lib/'catalog.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(dict(t,local_verified=avail[t['id']]) for t in ts)
    lines=['# Game catalog','',f'**{len(initial)} initial entries · {local} verified local initial snapshots · {len(ts)-len(initial)} optional candidates.**','','Verification here means bytes match a manifest, not commercial clearance or a Studio playtest. Genre labels are hints until inspected.','','## Initial collection','', '| Game | Template ID | Genre hint | Origin | Local snapshot | Rights |','|---|---|---|---|---|---|']
    def row(t):
        origin=md(t['source_type']); u=t.get('source_url'); origin=f'[{origin}]({u})' if u else origin
        return '| '+' | '.join([md(t['title']),f"`{t['id']}`",md(t.get('genre')),origin,'Verified bytes' if avail[t['id']] else 'Not local',md(t.get('rights_status'))])+' |'
    for t in sorted(initial,key=lambda t:(not avail[t['id']],t.get('priority',9),t['title'].casefold())):lines.append(row(t))
    lines+=['','## Optional candidates (not selected by default)','','| Game | Template ID | Genre hint | Origin | Local snapshot | Rights |','|---|---|---|---|---|---|']
    lines.extend(row(t) for t in ts if t.get('collection')!='initial');lines+=['','## Asset packs','','| Asset | ID | Local snapshot | Rights |','|---|---|---|---|']
    for t in assets:lines.append('| '+' | '.join([md(t['title']),f"`{t['id']}`",'Verified bytes' if verify(t) else 'Not local',md(t.get('rights_status'))])+' |')
    (ROOT/'docs/CATALOG.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'{len(ts)} total registry entries; {len(initial)} initial; {local} local initial; {sum(verify(t) for t in assets)} verified asset packs')
if __name__=='__main__':render()
