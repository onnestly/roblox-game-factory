#!/usr/bin/env python3
"""Index real local Frrazers WebP files; deterministic sampling, not semantic search."""
import argparse, json, re, random
from pathlib import Path
PAT=re.compile(r'^(\d+)_(\d{8})_(\d{6})(?:_(\d+))?\.webp$',re.I)
def inventory(root):
    for p in sorted(root.rglob('*.webp')):
        if p.is_symlink() or not p.is_file(): continue
        rel=p.relative_to(root); parts=[x.lower() for x in rel.parts[:-1]]
        if 'icons' in parts: continue
        m=PAT.fullmatch(p.name)
        if not m: continue
        with p.open('rb') as f: header=f.read(12)
        if header[:4]!=b'RIFF' or header[8:12]!=b'WEBP': continue
        yield {'path':rel.as_posix(),'universe_id':m[1],'date':m[2],'time':m[3],'variant':m[4], 'bytes':p.stat().st_size,'composition':None}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',required=True,type=Path);p.add_argument('--output',type=Path);p.add_argument('--sample',type=int);p.add_argument('--universe');p.add_argument('--seed',type=int,default=42);a=p.parse_args()
    if not a.root.is_dir(): p.error('Dataset directory missing; download/extract actual dataset first')
    if not a.output and a.sample is None: p.error('Choose --output and/or --sample')
    if a.sample is not None and not 1<=a.sample<=500: p.error('Sample must be 1–500')
    rows=[r for r in inventory(a.root) if not a.universe or r['universe_id']==a.universe]
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        temp=a.output.with_suffix(a.output.suffix+'.tmp');temp.write_text(''.join(json.dumps(r)+'\n' for r in rows),encoding='utf-8');temp.replace(a.output)
    if a.sample:
        rng=random.Random(a.seed); rng.shuffle(rows); selected=[]; seen=set()
        for r in rows:
            if r['universe_id'] not in seen: selected.append(r); seen.add(r['universe_id'])
            if len(selected)==a.sample: break
        if len(selected)<a.sample:
            used={r['path'] for r in selected};selected.extend([r for r in rows if r['path'] not in used][:a.sample-len(selected)])
        print(json.dumps(selected,indent=2))
    else: print(f'Indexed {len(rows)} matching files (visual composition not inferred).')
    return 0 if rows else 1
if __name__=='__main__': raise SystemExit(main())
