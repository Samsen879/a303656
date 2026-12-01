"""Check Wave 260 file and source pins, and optionally replay the exact receipts."""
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
heads = scope['audited_heads'] | scope['supporting_heads']
prior = scope['prior_heads']
sources = read('source-map.json')['sources']
assert len(sources) == len({r['local'] for r in sources}) == 23
for row in sources:
    b = (root/row['local']).read_bytes()
    ref = prior if '-prior/' in row['local'] else heads
    assert row['head'] == ref[str(row['pr'])]
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest() == row['git_blob'], row['local']

h91 = root/'dependencies/h91_crossphase.py'
assert sha256(h91.read_bytes()).hexdigest() == (
    '5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70'
)
for line in (root/'sources/2187/SHA256SUMS').read_text().splitlines():
    digest, rel = line.split(None,1)
    assert sha256((root/'sources/2187'/rel).read_bytes()).hexdigest() == digest, rel

ids = read('receipt-index.json')
assert len(ids) == len(set(ids)) == 11


for name, rel in [('pr2185-suite','replay.txt'),('pr2185-mutations','mutations.txt')]:
    assert (root/f'receipts/{name}.stdout').read_bytes() == (
        root/'sources/2185'/rel
    ).read_bytes()
assert (root/'receipts/pr2172-current.stdout').read_bytes()==(
    root/'receipts/pr2172-prior.stdout'
).read_bytes()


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


with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(check_receipt,ids))
print(f'Wave 260 PASS: {len(sources)} pinned Git blobs, {len(ids)} receipts'
      + (' replayed byte-identically' if args.full else ''))
