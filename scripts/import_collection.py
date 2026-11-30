#!/usr/bin/env python3
"""Import registered collection files from a real local directory or ZIP, conservatively."""
import argparse, json, re, subprocess, sys, tempfile, zipfile, shutil
from pathlib import Path, PurePosixPath
from sync_library import ROOT, CAT, verify

def norm(s): return re.sub(r'[^a-z0-9]','',s.casefold())
def unzip(src,dst):
    with zipfile.ZipFile(src) as z:
        if sum(i.file_size for i in z.infolist())>8*1024**3: raise ValueError('Expanded archive exceeds 8 GiB safety limit')
        for i in z.infolist():
            p=PurePosixPath(i.filename)
            if p.is_absolute() or '..' in p.parts or '\\' in i.filename or ':' in i.filename or (i.external_attr>>16)&0o170000==0o120000: raise ValueError('Unsafe archive entry')
            if i.is_dir(): continue
            if p.suffix.lower() not in ('.rbxl','.rbxlx') and not p.name.upper().startswith(('LICENSE','NOTICE','COPYING','README')): continue
            target=dst.joinpath(*p.parts);target.parent.mkdir(parents=True,exist_ok=True)
            if target.exists(): raise ValueError('Duplicate archive entry')
            with z.open(i) as s,target.open('wb') as d: shutil.copyfileobj(s,d)
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',choices=['jonahpwr','gamerkreep'],required=True);ap.add_argument('--input',required=True,type=Path);ap.add_argument('--dry-run',action='store_true'); a=ap.parse_args()
    if not a.input.exists():ap.error('Input does not exist')
    cat=json.loads(CAT.read_text())['templates'];initial=json.loads((ROOT/'library/initial_sources.json').read_text()); byid={t['id']:t for t in cat}
    if a.source=='jonahpwr':
        entries=[(t['id'],[t['source_path']]) for t in cat if t['id'].startswith('jonahpwr-')]; url=initial['github']
    else:
        entries=[(x['template_id'],[x['attachment_name'] or x['title']+'.rbxl']) for x in initial['devforum_inventory']];url=initial['devforum']
    with tempfile.TemporaryDirectory() as d:
        root=a.input
        if root.is_file():
            if not zipfile.is_zipfile(root): ap.error('Use a folder or ZIP')
            root=Path(d);unzip(a.input,root)
        files=[f for f in root.rglob('*') if f.is_file() and not f.is_symlink() and f.suffix.lower() in ('.rbxl','.rbxlx')]
        matched=set(); missing=0; imported=0
        for tid,names in entries:
            t=byid[tid]; wanted={norm(Path(n).stem) for n in names if n}; matches=[f for f in files if norm(f.stem) in wanted]
            if len(matches)!=1:
                print('MISSING_OR_AMBIGUOUS',tid,[str(f) for f in matches]);missing+=1;continue
            f=matches[0];matched.add(f)
            if t.get('local_path'):
                import hashlib
                same=hashlib.sha256(f.read_bytes()).hexdigest()==t.get('sha256') and verify(t)
                print('ALREADY_VERIFIED' if same else 'DIFFERENT_VERSION_MANUAL_REVIEW',tid);missing+=int(not same);continue
            print('MATCH',tid,f.name)
            if a.dry_run: continue
            # Preserve collection notices in the imported original manifest; source revision is a local SHA, not a fabricated Git commit.
            args=[sys.executable,str(ROOT/'scripts/import_place.py'),'--id',tid,'--file',str(f),'--source-url',url]
            notices=[q for q in root.rglob('*') if q.is_file() and not q.is_symlink() and q.name.upper().startswith(('LICENSE','NOTICE','COPYING'))]
            for q in notices: args.extend(['--notice',str(q)])
            res=subprocess.run(args);imported+=int(res.returncode==0);missing+=int(res.returncode!=0)
        for f in files:
            if f not in matched: print('UNMATCHED_MANUAL_IMPORT',f.name)
        print(f'Imported or deduplicated: {imported}; missing/ambiguous/conflicts: {missing}; dry run: {a.dry_run}')
    if not a.dry_run: subprocess.run([sys.executable,str(ROOT/'scripts/render_catalog.py')],check=True)
    return int(bool(missing))
if __name__=='__main__': raise SystemExit(main())
