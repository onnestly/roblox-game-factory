import json, tempfile, unittest, sys, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from sync_library import safe_path, verify
from index_thumbnails import inventory
from import_collection import norm, unzip
class Helpers(unittest.TestCase):
    def test_source_registry(self):
        rows=json.loads((ROOT/'library/templates.json').read_text())['templates']; local=[r for r in rows if r.get('local_path')]
        self.assertTrue(local);self.assertTrue(all(verify(r) for r in local))
    def test_safe_path(self):
        for p in ['../bad','/etc/passwd','C:/bad','x\\bad']:
            with self.assertRaises(ValueError):safe_path(p)
        self.assertEqual(safe_path('a/b.rbxl').as_posix(),'a/b.rbxl')
    def test_normalize(self): self.assertEqual(norm('Noob-Defense'),norm('Noob Defense'))
    def test_zip_traversal(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'archive.zip'
            with zipfile.ZipFile(p,'w') as z:z.writestr('../evil.rbxl','not a place')
            with self.assertRaises(ValueError):unzip(p,Path(d)/'out')
    def test_dataset_index(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'thumbs').mkdir();(p/'icons').mkdir()
            header=b'RIFF'+b'\0'*4+b'WEBP'
            (p/'thumbs/123_20260401_120000_1.webp').write_bytes(header)
            (p/'icons/123_20260401_120000.webp').write_bytes(header)
            (p/'thumbs/456_20260401_120000.webp').write_bytes(b'wrong format')
            rows=list(inventory(p));self.assertEqual(len(rows),1);self.assertEqual(rows[0]['universe_id'],'123');self.assertIsNone(rows[0]['composition'])
if __name__=='__main__':unittest.main()
