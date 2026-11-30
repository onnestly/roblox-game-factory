#!/usr/bin/env python3
"""Import actual local place files; no execution, no invented URLs or rights."""
import argparse, csv, hashlib, json, shutil, re
from pathlib import Path
from sync_library import ROOT, CAT, write_json, verify

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--id',required=True);p.add_argument('--file',required=True,type=Path);p.add_argument('--title');p.add_argument('--source-url');p.add_argument('--notice',type=Path,action='append',default=[]);a=p.parse_args()
 if not re.fullmatch(r'[a-z0-9-]+',a.id): p.error('Invalid ID')
 if not a.file.is_file() or a.file.is_symlink(): p.error('Actual regular file required')
 kind=a.file.suffix.lower().lstrip('.')
 if kind not in ('rbxl','rbxlx'): p.error('Expected RBXL/RBXLX; asset packs use separate registry')
 data=a.file.read_bytes()
 if not (data.startswith(b'<roblox!') or data.lstrip().startswith(b'<roblox')): p.error('Not a recognizable Roblox place')
 checksum=hashlib.sha256(data).hexdigest()
 excluded_path=ROOT/'library/excluded_versions.json'
 if excluded_path.exists() and any(a.id==x['excluded_id'] or checksum==x['record'].get('sha256') for x in json.loads(excluded_path.read_text())): p.error('Excluded alternate version; use canonical game')
 cat=json.loads(CAT.read_text());ts=cat['templates'];t=next((x for x in ts if x['id']==a.id),None)
 if t and t.get('local_path'):
  if verify(t) and t['sha256']==checksum: print('ALREADY VERIFIED',a.id);return
  p.error('Registered original already exists; choose new ID for a different version')
 if not t and not a.title: p.error('New IDs require --title')
 if t and t.get('source_type')=='github' and not a.source_url: p.error('GitHub snapshots should use sync_library.py; for an alternate source give exact --source-url')
 if t and t.get('source_revision'): p.error('Pinned revision exists; restore exact original via sync')
 for old in ts:
  if old.get('sha256')==checksum and old.get('id')!=a.id and verify(old):
   old.setdefault('duplicate_source_ids',[])
   if a.id not in old['duplicate_source_ids']:old['duplicate_source_ids'].append(a.id)
   if t: t['duplicate_of']=old['id'];t['download_status']='duplicate_of_verified_local';t['release_eligible']=False
   write_json(CAT,cat);print('DUPLICATE',old['id']);return
 if not t:
  t={'id':a.id,'title':a.title,'priority':2,'genre':'unknown','genre_verified':False,'collection':'initial','source_listing_verified':True};ts.append(t)
 if a.source_url:
  if not a.source_url.startswith('https://'):p.error('Source URL must use HTTPS')
  if t.get('source_url') and t['source_url']!=a.source_url: t.setdefault('alternate_sources',[]).append({'url':t['source_url'],'source_path':t.get('source_path')})
  t['source_url']=a.source_url
 else: t.setdefault('source_url',None)
 dest=ROOT/'library/sources'/a.id;man=ROOT/'library/manifests'/f'{a.id}.json'
 if dest.exists() or man.exists():p.error('Unregistered existing directory or manifest; inspect before importing')
 for notice in a.notice:
  if not notice.is_file() or notice.is_symlink() or notice.stat().st_size>5*1024**2: p.error('Invalid notice file')
 dest.mkdir(parents=True);name=a.file.name;target=dest/name;shutil.copyfile(a.file,target);rev='sha256:'+checksum
 files={name:checksum}
 for i,notice in enumerate(a.notice):
  rel=f'notices/{i:03d}-{notice.name}';d=dest/rel;d.parent.mkdir(exist_ok=True);shutil.copyfile(notice,d);files[rel]=hashlib.sha256(d.read_bytes()).hexdigest()
 t.update(source_type='user_upload',source_path=name,kind=kind,local_path=target.relative_to(ROOT).as_posix(),sha256=checksum,source_revision=rev,size_bytes=len(data),download_status='local_imported_unreviewed',rights_status='review_required',redistribution_status='review_required',audit_status='not_started',qa_status='not_started',release_eligible=False)
 write_json(man,{'source_url':t['source_url'],'source_path':name,'revision':rev,'files':files});write_json(CAT,cat)
 if not verify(t): raise RuntimeError('Import verification failed')
 print('VERIFIED',a.id,checksum)
if __name__=='__main__':main()
