"""Check nested replay ZIP custody without extracting or executing their code."""
from hashlib import sha256
from pathlib import Path
import re
import stat
from zipfile import ZipFile

ROUND=Path(__file__).resolve().parents[1]
for archive in sorted(ROUND.glob("S*/original/*.zip")):
    with ZipFile(archive) as z:
        entries=z.infolist()
        assert len(entries)<=5000 and sum(m.file_size for m in entries)<=32*1024**2
        names=set()
        files=set()
        for m in entries:
            name=m.filename.rstrip("/")
            assert m.orig_filename==m.filename and not m.flag_bits&1
            assert name not in names
            assert all(re.fullmatch(r"[A-Za-z0-9_.-]+",p) and p not in (".","..")
                       for p in name.split("/"))
            mode=stat.S_IFMT(m.external_attr>>16)
            assert mode in (0,stat.S_IFDIR if m.is_dir() else stat.S_IFREG)
            names.add(name)
            if not m.is_dir():
                files.add(name)
        manifest,=(n for n in files if n.rsplit("/",1)[-1] in ("SHA256SUMS","PACKAGE.sha256"))
        prefix=manifest.removesuffix(manifest.rsplit("/",1)[-1])
        covered=set()
        for line in z.read(manifest).decode().splitlines():
            digest,path=line.split(maxsplit=1)
            name=prefix+path.lstrip("* ")
            assert name in files and name not in covered and name!=manifest
            assert sha256(z.read(name)).hexdigest()==digest,name
            covered.add(name)
        assert covered|{manifest}==files
        print(archive.name,len(covered),sha256(archive.read_bytes()).hexdigest())
