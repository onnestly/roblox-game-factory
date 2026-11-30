#!/usr/bin/env python3
"""Offline consistency checks; not a Roblox Studio test or rights approval."""
import json, hashlib, sys, re
from pathlib import Path
from sync_library import ROOT,verify

def main():
    errors=[];notes=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
    t=json.loads((ROOT/'library/templates.json').read_text())['templates']; a=json.loads((ROOT/'library/assets.json').read_text())['assets']; cfg=json.loads((ROOT/'config.json').read_text()); idx=json.loads((ROOT/'references/thumbnail_examples/index.json').read_text())
    ids=[i['id'] for i in t+a];check(len(ids)==len(set(ids)),'Duplicate IDs');check(all(re.fullmatch(r'[a-z0-9-]+',i) for i in ids),'Malformed ID')
    for i in t+a:
        if i.get('local_path'):check(verify(i),'Hash/manifest mismatch '+i['id'])
        if i.get('release_eligible'):check(i.get('rights_status') not in ('review_required','unknown') and i.get('qa_status')=='passed','Unsupported release eligibility '+i['id'])
    for r in idx:
        p=ROOT/r['file'];check(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],'Missing/changed reference '+r['id'])
    check(cfg['thumbnail_variants']==5,'Expected five thumbnail variants');check(cfg['require_user_playtest'] and cfg['require_final_version_approval'],'Release gate disabled');check(cfg['default_template_collection']=='initial','Default collection changed')
    check(cfg['thumbnail_reference_pools']=={'v1':'local','v2':'local','v3':'frrazers','v4':'frrazers','v5':'frrazers'},'Reference pool mismatch')
    missing=[i['id'] for i in t if i.get('collection')=='initial' and not i.get('local_path')];notes.append(f'{len(missing)} initial records are not local; not counted as verified files')
    print(f'{len(t)} game records, {sum(verify(i) for i in t)} local verified; {len(a)} asset records, {sum(verify(i) for i in a)} local verified; {len(idx)} reference records')
    for n in notes: print('NOTE:',n)
    for e in errors: print('ERROR:',e)
    print('PASS: offline consistency only' if not errors else 'FAIL')
    return int(bool(errors))
if __name__=='__main__':raise SystemExit(main())
