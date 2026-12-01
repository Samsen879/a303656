"""Verify the immutable original archives and run selected exact controls."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
from stat import S_IFLNK, S_IFMT
from subprocess import run
from sys import executable, stdout
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
O4=("2276","O4_round4_repro.zip","O4_round4","SHA256SUMS.txt",51,
    ("verify_o4.py","independent_checks/primitive_row_witnesses.py",
     "independent_checks/circle_primepower_codec.py","independent_checks/smoothing_gram_sanity.py"),
    ("O4_round4_proof.md","positive_moment_lemma.md","verify_o4.py"))
O5=("2283","O5_H91_replay.zip","O5_H91","MANIFEST.sha256",98,
    ("research/protected_identities_stdlib.py","agents/independent_audit/order_gate_1000.py",
     "agents/independent_audit/general_index_identity.py"),
    ("O5_H91_report_zh.md","O5_minimal.py"))


def archive(spec, temp=None):
    pr,zfile,folder,sha_file,count,jobs,pin=spec
    sources=ROOT/"sources"/pr
    stem=folder+"/"
    with ZipFile(sources/zfile) as z:
        blobs={}
        for entry in z.infolist():
            p=PurePosixPath(entry.filename)
            assert p.parts and p.parts[0]==folder and ".." not in p.parts and not p.is_absolute()
            assert S_IFMT(entry.external_attr>>16)!=S_IFLNK
            if not entry.is_dir():
                f=entry.filename.removeprefix(stem)
                assert f not in blobs
                blobs[f]=z.read(entry)
        manifest={}
        for line in blobs[sha_file].decode().splitlines():
            digest,path=line.split("  ",1)
            assert len(digest)==64 and path not in manifest
            manifest[path]=digest
        assert len(manifest)==count and set(manifest)==set(blobs)-{sha_file}
        assert all(sha256(blobs[f]).hexdigest()==digest for f,digest in manifest.items())
        for f in pin:
            assert blobs[f]==(sources/f).read_bytes(),f
        print(f"{pr}: verified {count} manifest files and {len(pin)} matching draft blobs",flush=True)
        if temp is None:
            return
        out=temp/folder
        for name,data in blobs.items():
            path=out/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        for job in jobs:
            proc=run([executable,"-I","-B",job],cwd=out,capture_output=True,check=True)
            assert not proc.stderr,proc.stderr
            print(f"{pr}: PASS {job}",flush=True)
            stdout.buffer.write(proc.stdout)
            stdout.flush()


if __name__=="__main__":
    with TemporaryDirectory(prefix="wave271-archives-") as tmp:
        for spec in (O4,O5):
            archive(spec,Path(tmp))
