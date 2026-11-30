"""Verify Wave 38 pins and rerun both exact independent audits."""
from pathlib import Path
import json
from hashlib import sha1,sha256
import runpy

ROOT=Path(__file__).resolve().parent

def main():
    for item in json.loads((ROOT/'source-map.json').read_text()):
        data=(ROOT/item['file']).read_bytes()
        assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==item['blob'],item['file']
    for f,h in json.loads((ROOT/'manifest.json').read_text()).items():
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h,f
    for entry in ('norm_projection.py','boolean.py'):
        runpy.run_path(str(ROOT/entry))['main']()

if __name__=='__main__':
    main()
