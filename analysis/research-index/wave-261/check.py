"""Check Wave 261 file and source pins, and optionally replay the exact receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument('--full', action='store_true')
args = parser.parse_args()


def read(name):
    return loads((root/name).read_text())


manifest = read('manifest.json')
files = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert files == set(manifest) | {'manifest.json'}
for name, digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name

scope = read('scope.json')
heads=scope['audited_heads']
sources=read('source-map.json')['sources']
assert len(sources)==len({row['local'] for row in sources})==6
for row in sources:
    b=(root/row['local']).read_bytes()
    assert row['head']==heads[str(row['pr'])]
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==row['git_blob']
assert sha256((root/'M1-source.zip').read_bytes()).hexdigest()==scope['M1']['archive_sha256']
ids=read('receipt-index.json')
assert len(ids)==len(set(ids))==4


def check_receipt(name):
    receipt = read(f'receipts/{name}.json')
    assert receipt['id'] == name and receipt['exit_code'] == 0
    output = []
    for stream in ('stdout','stderr'):
        row = receipt[stream]
        b = (root/row['path']).read_bytes()
        assert sha256(b).hexdigest() == row['sha256'], row['path']
        output.append(b)
    if args.full:
        p = run(receipt['argv'], cwd=root/receipt['cwd'], capture_output=True, timeout=360)
        assert p.returncode == 0 and (p.stdout,p.stderr) == tuple(output), name


with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(check_receipt,ids))
print(f'Wave 261 PASS: {len(sources)} pinned Git blobs, {len(ids)} receipts'
      + (' replayed byte-identically' if args.full else ''))
