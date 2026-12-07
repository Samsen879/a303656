"""Inspect the three intake ZIPs without executing or extracting their members."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile

ROUND = Path(__file__).resolve().parents[1]
for archive in sorted(ROUND.glob("S*/code/replay.zip")):
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        names = {item.filename for item in entries}
        assert len(names) == len(entries) and sum(i.file_size for i in entries) < 8 * 1024**2
        for item in entries:
            name = item.filename
            assert re.fullmatch(r"[A-Za-z0-9_./-]+", name) and not name.startswith("/")
            assert all(part not in ("", ".", "..") for part in name.split("/"))
            assert PurePosixPath(name).suffix in (".py",".cpp",".txt",".md",".json",".log") or name=="SHA256SUMS"
            assert stat.S_IFMT(item.external_attr >> 16) in (0, stat.S_IFREG)
            assert not item.flag_bits & 1
        pins = dict((line.split(maxsplit=1)[1].lstrip("* "), line.split()[0])
                    for line in z.read("SHA256SUMS").decode().splitlines() if line.strip())
        assert set(pins) == names - {"SHA256SUMS"}
        for name, digest in pins.items():
            assert sha256(z.read(name)).hexdigest() == digest, name
        print(archive.parent.parent.name,sha256(archive.read_bytes()).hexdigest(),len(pins),"members verified")
