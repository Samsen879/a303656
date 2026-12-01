from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from json import loads
from pathlib import Path
from runpy import run_path
import os
import sys
from zipfile import ZipFile

here = Path(__file__).resolve().parent
mode, arc, zip_path = sys.argv[1:]
base = Path(arc).resolve()
offered = Path(zip_path).resolve()
pin = loads((here/'archive-pin.json').read_text())
assert sha256(offered.read_bytes()).hexdigest() == pin['archive_sha256']
with ZipFile(offered) as z:
    manifest = z.read('n6/SHA256SUMS.txt')
    assert manifest == (base/'SHA256SUMS.txt').read_bytes()
    assert sha256(manifest).hexdigest() == pin['manifest_sha256']
    entries = [line.split(maxsplit=1) for line in manifest.decode().splitlines()]
    assert len(entries) == len({name for _,name in entries}) == pin['entries']
    for digest,name in entries:
        raw = (base/name).read_bytes()
        assert raw == z.read('n6/'+name)
        assert sha256(raw).hexdigest() == digest
print('N6 archive and 107 extracted files verified', flush=True)
if mode == 'provision':
    sys.exit()
assert mode == 'full'
old = here/'sources/2147/verify.py'
assert sha256(old.read_bytes()).hexdigest() == pin['old_verifier_sha256']
os.chdir(base)
sys.argv = [str(here/'sources/2155/verify.py'),str(old)]
with redirect_stdout(StringIO()) as out:
    run_path(sys.argv[0],run_name='__main__')
lines = out.getvalue().splitlines()
assert lines[-1] == 'interior hits 0, endpoint height-class hits 0'
set_line, = [x for x in lines if x.startswith('set digests')]
assert set_line.split()[4] == '19f803291dc5f60e70e5501ae54d4f64768c73f0d81399901d6f4fdb360d0935'
for line in lines:
    if not line.startswith('exact_count'):
        print(line)

# Re-run the inherited genuine seven-row controls, keeping derived writes in memory.
save = Path.write_text
generated = {}
def capture(p, text, *args, **kwargs):
    assert p.resolve() == (base/'independent/out-of-height-controls.json').resolve()
    generated.update({row["U_tag"]:row for row in loads(text)})
    return len(text)

Path.write_text = capture
try:
    with redirect_stdout(StringIO()):
        run_path(str(base/'independent/out_of_height_controls.py'),run_name='__main__')
finally:
    Path.write_text = save
assert sorted(generated) == [727818523,4191341915]
spec = loads((base/'elimination/phase_spec.json').read_text())
blocks = [int(x,16) for x in spec['q_hex']]
J,K = 18445783,32285041
assert J in blocks and K in blocks
for tag,row in sorted(generated.items()):
    assert row['original_gaussian_norms'] and row['all42_inert']
    assert not row['ordinary_height'] and row['every_minus_phase_fails_height']
    for factor in (J,K):
        i = blocks.index(factor)
        assert spec['upper'][i] == 1 and row['address'][i] in (0,1)
    print('Inherited no-height tag',tag,'keeps J and K intact; log2 floor',
          row['n_over_H_floor_log2'])
