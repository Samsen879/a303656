"""Recreate the exact verified ordinary-file replay from the pinned prior source."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import sys

def main(base, output):
    overlay = Path(__file__).resolve().parent
    manifest = (overlay / "SHA256SUMS.txt").read_bytes()
    output.mkdir()
    for row in manifest.decode().splitlines():
        digest, name = row.split()
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts:
            raise SystemExit(f"Invalid relative manifest path: {name}")
        source = overlay / path
        if not source.is_file():
            source = base / path
        data = source.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise SystemExit(f"Exact source digest mismatch: {name}")
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (output / "SHA256SUMS.txt").write_bytes(manifest)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: assemble.py PREDECESSOR_DIR NEW_OUTPUT_DIR")
    main(Path(sys.argv[1]).resolve(strict=True), Path(sys.argv[2]))
