#!/usr/bin/env python3
"""Verify catalogued local uploads and fetch only catalogued GitHub projects. Never execute upstream code."""
import argparse, hashlib, io, json, os, re, subprocess, tarfile, tempfile
from pathlib import Path, PurePosixPath
ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT / 'library/templates.json'

def git(*args):
    return subprocess.check_output(['git', *map(str,args)], stderr=subprocess.PIPE, timeout=300)

def sha(data): return hashlib.sha256(data).hexdigest()

def write_json(path, data):
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    os.replace(tmp,path)

def safe_path(name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name or not p.parts: raise ValueError(f'Unsafe path: {name}')
    return Path(*p.parts)

def digest_folder(folder):
    return {f.relative_to(folder).as_posix():sha(f.read_bytes()) for f in sorted(folder.rglob('*')) if f.is_file() and not f.is_symlink()}

def verify(t):
    if not t.get('local_path') or not t.get('source_revision') or not t.get('sha256'): return False
    try:
        is_asset=t.get('entry_type')=='asset_pack'
        folder=ROOT/'library'/('asset_sources' if is_asset else 'sources')/t['id']; manifest=json.loads((ROOT/'library'/('asset_manifests' if is_asset else 'manifests')/f"{t['id']}.json").read_text(encoding='utf-8'))
        files=digest_folder(folder)
        if any(f.is_symlink() for f in folder.rglob('*')): return False
        target=ROOT/safe_path(t['local_path'])
        actual=sha(target.read_bytes()) if t['kind'] in ('rbxl','rbxm','rbxlx') else sha(json.dumps(files,sort_keys=True).encode())
        return manifest['files']==files and manifest['revision']==t['source_revision'] and manifest['source_url']==t['source_url'] and actual==t['sha256']
    except (OSError,ValueError,KeyError): return False

def export(repo, revision, t, dest):
    files=git('-C',repo,'ls-tree','-r','--name-only',revision).decode().splitlines()
    if t['kind']=='rbxl':
        path=t['source_path']; safe_path(path)
        data=git('-C',repo,'show',f'{revision}:{path}')
        if not (data.startswith(b'<roblox!') or data.lstrip().startswith(b'<roblox')): raise ValueError('Not a Roblox place; possible LFS pointer or missing binary')
        (dest/safe_path(path)).parent.mkdir(parents=True,exist_ok=True)
        (dest/safe_path(path)).write_bytes(data)
        for f in files:
            if '/' not in f and f.upper().startswith(('LICENSE','NOTICE','COPYING','README')):
                (dest/safe_path(f)).write_bytes(git('-C',repo,'show',f'{revision}:{f}'))
    else:
        if t['source_path']!='.': raise ValueError('Unsupported project path')
        archive=git('-C',repo,'archive','--format=tar',revision)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            for m in tar:
                f=dest/safe_path(m.name)
                if m.isdir(): f.mkdir(parents=True,exist_ok=True); continue
                if not m.isfile(): raise ValueError('Non-regular archive entry')
                f.parent.mkdir(parents=True,exist_ok=True)
                data=tar.extractfile(m).read()
                if data.startswith(b'version https://git-lfs.github.com/spec/v1'): raise ValueError('Git LFS content not present')
                f.write_bytes(data)
        if not any(f.suffix.lower() in ('.lua','.luau','.ts','.rbxl','.rbxlx') for f in dest.rglob('*') if f.is_file()): raise ValueError('No recognizable game source files')
    return digest_folder(dest)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--id',action='append',default=[]); ap.add_argument('--all',action='store_true'); ap.add_argument('--priority',type=int); ap.add_argument('--verify',action='store_true'); ap.add_argument('--list',action='store_true')
    ap.add_argument('--initial',action='store_true',help='Only initial game collection')
    ap.add_argument('--assets',action='store_true',help='Use local asset catalog instead of game templates')
    a=ap.parse_args(); cat=json.loads(CAT.read_text(encoding='utf-8')); templates=json.loads((ROOT/'library/assets.json').read_text(encoding='utf-8'))['assets'] if a.assets else cat['templates']; 
    if a.initial:
        if a.assets: ap.error('--initial applies to games only')
        templates=[t for t in templates if t.get('collection')=='initial']
    ids={t['id'] for t in templates}
    if set(a.id)-ids: ap.error('Unknown ID: '+', '.join(set(a.id)-ids))
    selected=[t for t in templates if (a.id and t['id'] in a.id) or (not a.id and (a.priority is None or t['priority']<=a.priority))]
    if not (a.id or a.all or a.priority is not None or a.verify or a.list or a.initial): ap.error('Choose --id, --all, --priority, --list or --verify')
    if a.list:
        for t in selected: print(t['id'],t['kind'],t['download_status'],t['rights_status'])
        return 0
    errors=0
    with tempfile.TemporaryDirectory() as work:
        repos={}
        for t in selected:
            try:
                if not re.fullmatch(r'[a-z0-9-]+',t['id']): raise ValueError('Invalid template ID')
                if verify(t): print('VERIFIED',t['id']); continue
                if a.verify: raise ValueError('No verified local snapshot')
                if t.get('source_type') == 'devforum': raise ValueError('Download the exact place from the author post, then run scripts/import_place.py --id '+t['id']+' --file PATH')
                if t.get('source_type') == 'user_upload': raise ValueError('Local upload missing or changed; restore exact original from local backup; never fetch a substitute')
                dest=ROOT/'library/sources'/t['id']; manifest=ROOT/'library/manifests'/f"{t['id']}.json"
                restoring=bool(t.get('local_path') or t.get('sha256'))
                if restoring and (dest.exists() or not (t.get('source_revision') and t.get('sha256') and manifest.is_file())): raise ValueError('Existing snapshot failed verification; restore original, do not overwrite')
                url=t['source_url']; rev=t.get('source_revision')
                if not re.fullmatch(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',url): raise ValueError('Unsupported source URL')
                if rev and not re.fullmatch(r'[a-f0-9]{40,64}',rev): raise ValueError('Invalid revision')
                key=(url,rev)
                if key not in repos:
                    repo=Path(work)/('repo-'+str(len(repos)))
                    git('init','--bare',repo); git('-C',repo,'fetch','--depth=1',url,rev or 'HEAD')
                    resolved=git('-C',repo,'rev-parse','FETCH_HEAD').decode().strip(); repos[key]=(repo,resolved)
                repo,resolved=repos[key]
                dest=ROOT/'library/sources'/t['id']; manifest=ROOT/'library/manifests'/f"{t['id']}.json"
                if dest.exists() or (manifest.exists() and not restoring): raise ValueError('Unregistered existing snapshot; manual inspection required')
                dest.parent.mkdir(parents=True,exist_ok=True); manifest.parent.mkdir(parents=True,exist_ok=True)
                with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
                    stage=Path(temp)/'snapshot'; stage.mkdir(); files=export(repo,resolved,t,stage)
                    checksum=files[t['source_path']] if t['kind']=='rbxl' else sha(json.dumps(files,sort_keys=True).encode())
                    if restoring:
                        old=json.loads(manifest.read_text(encoding='utf-8'))
                        if checksum!=t['sha256'] or files!=old['files'] or resolved!=old['revision'] or url!=old['source_url']: raise ValueError('Restored snapshot does not match pinned manifest')
                    stage.rename(dest)
                write_json(manifest,{'source_url':url,'source_path':t['source_path'],'revision':resolved,'files':files})
                t.update(source_revision=resolved,local_path=(dest/(t['source_path'] if t['kind']=='rbxl' else '.')).relative_to(ROOT).as_posix(),sha256=checksum,download_status='downloaded_unreviewed')
                write_json(CAT,cat); print('FETCHED',t['id'],resolved,checksum)
            except (OSError,ValueError,KeyError,subprocess.SubprocessError,tarfile.TarError) as e:
                errors+=1; print('BLOCKED',t['id'],str(e));
    return int(bool(errors))
if __name__=='__main__': raise SystemExit(main())
