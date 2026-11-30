"""Verify Wave 39 source pins, complete K5 join, and exact CRT replay."""
from pathlib import Path
from hashlib import sha1,sha256
import json
import runpy

ROOT=Path(__file__).resolve().parent

def main():
    for m in json.loads((ROOT/'source-map.json').read_text()):
        b=(ROOT/m['file']).read_bytes()
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==m['blob'],m['file']
    for name,h in json.loads((ROOT/'manifest.json').read_text()).items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for entry in ('k5_audit.py','crt_check.py'):
        runpy.run_path(str(ROOT/entry))['main']()
    assert (ROOT/'receipts/1108.stdout').read_bytes()==(ROOT/'sources/1108/replay.txt').read_bytes()
    print('1108 matched unit divisions: 960')

if __name__=='__main__':
    main()
