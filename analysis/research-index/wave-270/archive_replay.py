"""Validate the immutable O3 ZIP before replaying its 13 short offline controls."""
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources/2275"
NAME="A303656_O3_round4"
ARCHIVE=SRC/"A303656_O3_round4_bundle.zip"


def read_and_verify():
    raw=ARCHIVE.read_bytes()
    assert len(raw)==92498 and sha256(raw).hexdigest()==(
        "1a09bc97d70513e97b1c4583f182dd18960f4911678fefc61dec2a94bfeceebd")
    with ZipFile(ARCHIVE) as z:
        files={}
        for entry in z.infolist():
            path=PurePosixPath(entry.filename)
            assert not path.is_absolute() and ".." not in path.parts and path.parts[0]==NAME
            if entry.is_dir():
                continue
            name=path.relative_to(NAME).as_posix()
            assert name not in files and (entry.external_attr>>16)&0o170000!=0o120000
            files[name]=z.read(entry)
    index=json.loads(files["MANIFEST.json"])
    assert len(files)==43 and set(index)==set(files)-{"MANIFEST.json"}
    for name,row in index.items():
        assert row["bytes"]==len(files[name]) and row["sha256"]==sha256(files[name]).hexdigest(),name
    for name,original in (("A303656_O3_core_verify.py","A303656_O3_core_verify.py"),
                          ("full_ideal_gate.py","gaussian_agent/full_ideal_gate.py"),
                          ("A303656_O3_round4_report.md","A303656_O3_round4_report.md")):
        assert (SRC/name).read_bytes()==files[original]
    return files


def main():
    files=read_and_verify()
    print("PASS appended archive byte SHA-256, 43 files, 42 manifest rows, three pinned source matches")
    with TemporaryDirectory(prefix="wave270-o3-") as tmp:
        folder=Path(tmp)
        for name,raw in files.items():
            path=folder/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(raw)
        proc=run([executable,"-I","-B",str(folder/"replay_all.py")],cwd=folder,
                 capture_output=True,check=True)
        assert not proc.stderr and proc.stdout.count(b"PASS ")==13
        print(proc.stdout.decode(),end="")


if __name__=="__main__":
    main()
