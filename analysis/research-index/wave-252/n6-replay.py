from pathlib import Path
import runpy, sys, os
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO

root = Path(__file__).resolve().parent
base = Path(sys.argv[1]).resolve()
manifest = (base/'SHA256SUMS.txt').read_bytes()
assert manifest == (root/'sources/2140/SHA256SUMS.original.txt').read_bytes()
entries = [line.split(maxsplit=1) for line in manifest.decode().splitlines()]
assert len(entries) == 107 == len({name for _, name in entries})
for digest, name in entries:
    assert sha256((base/name).read_bytes()).hexdigest() == digest, name
print("107 archive files match the pinned manifest", flush=True)
os.chdir(base)
outputs = {}
original_text, original_bytes = Path.read_text, Path.read_bytes

def read_text(path, *args, **kwargs):
    key = path.resolve()
    return outputs[key] if key in outputs else original_text(path, *args, **kwargs)

def read_bytes(path, *args, **kwargs):
    key = path.resolve()
    return outputs[key].encode() if key in outputs else original_bytes(path, *args, **kwargs)

def write_text(path, value, *args, **kwargs):
    key = path.resolve()
    assert key.is_relative_to(base) and key.suffix == ".json"
    outputs[key] = value
    return len(value)

Path.read_text, Path.read_bytes, Path.write_text = read_text, read_bytes, write_text
for rel in """
chart_audit/rebuild_menu.py
independent/rebuild.py
elimination/two_phase_uniqueness.py
independent/out_of_height_controls.py
independent/plus_catalog_dual.py
independent/exchange_neighbors_release.py
independent/release_endpoint_phase.py
independent/endpoint_dyadic_certificate.py
chart_audit/endpoint_shelves.py
chart_audit/audit_exchange_release_family.py
chart_audit/audit_release_endpoints.py
root/five_large_complements.py
""".split():
    source = base / rel
    original_path = sys.path[:]
    sys.path.insert(0, str(source.parent))
    with redirect_stdout(StringIO()):
        runpy.run_path(str(source), run_name="__main__")
    print(rel, "PASS", flush=True)
    sys.path[:] = original_path
