"""Verify Wave 255 source pins and receipts and optionally replay all checks."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument('--full',action='store_true')
parser.add_argument('--archive',type=lambda p: str(Path(p).resolve()))
parser.add_argument('--zip',type=lambda p: str(Path(p).resolve()))
args = parser.parse_args()
def read(name):
    return loads((root/name).read_text())
manifest = read('manifest.json')
assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()} == (
    set(manifest)|{'manifest.json'}
)
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name
sources = read('source-map.json')['sources']
scope = read('scope.json')
heads = scope['audited_heads'] | scope['dependency_heads']
assert len(sources) == len({r['local'] for r in sources}) == 9
for row in sources:
    b = (root/row['local']).read_bytes()
    assert row['head'] == heads[str(row['pr'])]
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest() == row['git_blob']
ids = read('receipt-index.json')
assert len(ids) == len(set(ids)) == 7
def check_receipt(name):
    rec = read(f'receipts/{name}.json')
    assert rec['id'] == name and rec['exit_code'] == 0 and rec['wall_seconds'] > 0
    expected = []
    for stream in ('stdout','stderr'):
        row = rec[stream]
        b = (root/row['path']).read_bytes()
        assert sha256(b).hexdigest() == row['sha256']
        expected.append(b)
    if args.full:
        argv = rec['argv'][:]
        if name == 'n6-full':
            if args.archive:
                argv[-2] = args.archive
            if args.zip:
                argv[-1] = args.zip
        if name == 'addresses' and args.archive:
            argv[-1] = args.archive
        proc = run(argv,cwd=root/rec['cwd'],capture_output=True,timeout=900)
        assert proc.returncode == 0 and (proc.stdout,proc.stderr) == tuple(expected), name
with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(check_receipt,ids))
print(f'Wave 255 PASS: {len(sources)} pinned Git blobs, {len(ids)} receipts'
      + (' replayed byte-identically' if args.full else ''))
