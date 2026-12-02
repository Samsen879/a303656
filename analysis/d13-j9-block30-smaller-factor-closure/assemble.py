from hashlib import sha256
from pathlib import Path, PurePosixPath
import sys
src=Path(__file__).resolve().parent
prior=Path(sys.argv[1]).resolve(strict=True)
out=Path(sys.argv[2])
out.mkdir()
manifest=(src/"SHA256SUMS").read_bytes()
for row in manifest.decode().splitlines():
    digest,name=row.split()
    n=PurePosixPath(name)
    if n.is_absolute() or ".." in n.parts: raise ValueError(name)
    supplied=src/n
    if not supplied.is_file():
        if not name.startswith("ancestor/"): raise FileNotFoundError(name)
        supplied=prior/name.removeprefix("ancestor/")
    raw=supplied.read_bytes()
    if sha256(raw).hexdigest()!=digest: raise ValueError(name)
    dest=out/n
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(raw)
(out/"SHA256SUMS").write_bytes(manifest)
