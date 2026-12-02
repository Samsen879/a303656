"""Check Wave 258 file and source pins, and optionally replay the exact receipts."""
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
heads = scope['supporting_heads'] | scope['audited_heads']
sources = read('source-map.json')['sources']
assert len(sources) == len({r['local'] for r in sources}) == 10
for row in sources:
    b = (root/row['local']).read_bytes()
    assert row['head'] == heads[str(row['pr'])]
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest() == row['git_blob'], row['local']

archive = root/'archive'
original = (archive/'MANIFEST.sha256').read_bytes()
assert sha256(original).hexdigest() == '0c2bdc29f116359eb7f7ae07d38b55a12820f7e851ab8a2d9d9969e40f50e667'
subset = (archive/'SHA256SUMS').read_text().splitlines()
assert len(subset) == len(set(subset)) == 21 and set(subset) <= set(original.decode().splitlines())
for line in subset:
    digest, rel = line.split(None,1)
    assert sha256((archive/rel).read_bytes()).hexdigest() == digest, rel

ids = read('receipt-index.json')
assert len(ids) == len(set(ids)) == 14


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
        p = run(receipt['argv'], cwd=root/receipt['cwd'], capture_output=True, timeout=180)
        assert p.returncode == 0 and (p.stdout,p.stderr) == tuple(output), name


with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(check_receipt,ids))
print(f'Wave 258 PASS: {len(sources)} pinned Git blobs, {len(subset)} N1 archive files, {len(ids)} receipts'
      + (' replayed byte-identically' if args.full else ''))
