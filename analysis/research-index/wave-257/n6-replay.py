from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from json import loads
from pathlib import Path
from runpy import run_path
import os
import sys
from zipfile import ZipFile

here=Path(__file__).resolve().parent
mode,arc,zip_path=sys.argv[1:]
base=Path(arc).resolve()
offered=Path(zip_path).resolve()
pin=loads((here/'archive-pin.json').read_text())
assert sha256(offered.read_bytes()).hexdigest()==pin['archive_sha256']
with ZipFile(offered) as z:
    manifest=z.read('n6/SHA256SUMS.txt')
    assert manifest==(base/'SHA256SUMS.txt').read_bytes()
    assert sha256(manifest).hexdigest()==pin['manifest_sha256']
    entries=[line.split(maxsplit=1) for line in manifest.decode().splitlines()]
    assert len(entries)==len({name for _,name in entries})==pin['entries']
    for digest,name in entries:
        raw=(base/name).read_bytes()
        assert raw==z.read('n6/'+name)
        assert sha256(raw).hexdigest()==digest
print('N6 archive and 107 source members verified',flush=True)
if mode=='provision':
    sys.exit()
assert mode=='full'
os.chdir(base)
p=here/'sources/2170/verify.py'
with redirect_stdout(StringIO()) as out:
    run_path(str(p),run_name='__main__')
lines=out.getvalue().splitlines()
assert lines[-1].startswith('RATIONAL 464788992 ') and lines[-1].endswith('height floor 15746')
for line in lines:
    if not line.startswith('exact_count'):
        print(line)
